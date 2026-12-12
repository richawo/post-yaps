// Package postyaps is the official Go SDK for Post Yaps, a social media API and
// scheduler for AI agents: draft, schedule and publish posts to TikTok,
// Instagram, LinkedIn, X (Twitter), YouTube, Facebook Pages, Pinterest,
// Bluesky, Mastodon, Discord and Telegram through one API.
//
//	client, err := postyaps.NewClient("") // reads POST_YAPS_API_KEY
//	channels, err := client.Channels.List(ctx)
//	draft, err := client.Posts.Quick(ctx, map[string]any{
//		"caption":    "Dark mode is here.",
//		"channelIds": []string{"..."},
//	})
//
// Calls that create or schedule send an Idempotency-Key, and retries reuse it,
// so a lost response never creates a duplicate. Responses are decoded into
// Result (a JSON object); use Client.Do to decode into your own types.
package postyaps

import (
	"bytes"
	"context"
	"crypto/rand"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"math"
	mrand "math/rand"
	"net/http"
	"net/url"
	"os"
	"strconv"
	"strings"
	"time"
)

// Version is the client version, sent in the User-Agent header.
const Version = "0.1.0"

// DefaultBaseURL is the production API.
const DefaultBaseURL = "https://post.yaps.ai/api/v1"

// Result is a decoded JSON object from the API.
type Result = map[string]any

// Query holds query parameters. Slices are sent comma-separated.
type Query = map[string]any

// Client calls the Post Yaps API. Create one with NewClient.
type Client struct {
	services
	apiKey        string
	baseURL       string
	httpClient    *http.Client
	maxRetries    int
	maxRetryDelay time.Duration
}

// Option configures a Client.
type Option func(*Client)

// WithBaseURL points the client at another API base URL.
func WithBaseURL(u string) Option { return func(c *Client) { c.baseURL = strings.TrimRight(u, "/") } }

// WithHTTPClient replaces the HTTP client.
func WithHTTPClient(h *http.Client) Option { return func(c *Client) { c.httpClient = h } }

// WithMaxRetries sets how often safe requests are retried. Default 2.
func WithMaxRetries(n int) Option { return func(c *Client) { c.maxRetries = n } }

// WithMaxRetryDelay sets the longest Retry-After the client waits for. Default 60s.
func WithMaxRetryDelay(d time.Duration) Option { return func(c *Client) { c.maxRetryDelay = d } }

// NewClient creates a client. An empty apiKey reads POST_YAPS_API_KEY.
// Create a key in Post Yaps under Settings, Automation access.
func NewClient(apiKey string, opts ...Option) (*Client, error) {
	if apiKey == "" {
		apiKey = os.Getenv("POST_YAPS_API_KEY")
	}
	if apiKey == "" {
		return nil, errors.New("postyaps: pass an API key or set POST_YAPS_API_KEY; create one in Post Yaps under Settings, Automation access")
	}
	c := &Client{apiKey: apiKey, baseURL: DefaultBaseURL, httpClient: &http.Client{Timeout: 60 * time.Second}, maxRetries: 2, maxRetryDelay: 60 * time.Second}
	for _, opt := range opts {
		opt(c)
	}
	c.initServices()
	return c, nil
}

// RequestOption changes one request.
type RequestOption func(*requestOptions)

type requestOptions struct{ idempotencyKey string }

// WithIdempotencyKey sets the Idempotency-Key. Reuse the key from an Error to
// retry a request whose outcome you did not see.
func WithIdempotencyKey(key string) RequestOption {
	return func(o *requestOptions) { o.idempotencyKey = key }
}

// Error is a non-2xx response. Message says what went wrong and what to do next.
type Error struct {
	StatusCode int
	Message    string
	Issues     []any
	// RetryAfter is the wait the server asked for on 429 responses.
	RetryAfter time.Duration
	// IdempotencyKey is the key the request was sent with. Reuse it to retry safely.
	IdempotencyKey string
	Body           []byte
}

func (e *Error) Error() string { return fmt.Sprintf("post yaps: HTTP %d: %s", e.StatusCode, e.Message) }

func (c *Client) call(ctx context.Context, method, path string, params map[string]string, body any, query Query, keyed bool, opts []RequestOption) (Result, error) {
	data, err := c.send(ctx, method, path, params, body, query, keyed, opts)
	if err != nil || len(data) == 0 {
		return nil, err
	}
	var out Result
	if err := json.Unmarshal(data, &out); err != nil {
		return nil, fmt.Errorf("postyaps: decoding response: %w", err)
	}
	return out, nil
}

func (c *Client) callBytes(ctx context.Context, method, path string, params map[string]string, body any, query Query, keyed bool, opts []RequestOption) ([]byte, error) {
	return c.send(ctx, method, path, params, body, query, keyed, opts)
}

// Do calls any endpoint and decodes the JSON response into out (which may be nil).
func (c *Client) Do(ctx context.Context, method, path string, body any, query Query, out any, opts ...RequestOption) error {
	keyed := method == http.MethodPost || method == http.MethodPut
	data, err := c.send(ctx, method, path, nil, body, query, keyed, opts)
	if err != nil || out == nil || len(data) == 0 {
		return err
	}
	return json.Unmarshal(data, out)
}

func newUUID() string {
	var b [16]byte
	_, _ = rand.Read(b[:])
	b[6] = b[6]&0x0f | 0x40
	b[8] = b[8]&0x3f | 0x80
	return fmt.Sprintf("%x-%x-%x-%x-%x", b[0:4], b[4:6], b[6:8], b[8:10], b[10:])
}

func encodeQuery(query Query) string {
	values := url.Values{}
	for key, value := range query {
		switch v := value.(type) {
		case nil:
		case []string:
			values.Set(key, strings.Join(v, ","))
		case []any:
			parts := make([]string, len(v))
			for i, p := range v {
				parts[i] = fmt.Sprint(p)
			}
			values.Set(key, strings.Join(parts, ","))
		default:
			values.Set(key, fmt.Sprint(v))
		}
	}
	return values.Encode()
}

// send retries only requests that are safe to repeat: reads, and writes that
// carry an Idempotency-Key (the server replays the original result).
func (c *Client) send(ctx context.Context, method, path string, params map[string]string, body any, query Query, keyed bool, opts []RequestOption) ([]byte, error) {
	o := requestOptions{}
	for _, opt := range opts {
		opt(&o)
	}
	for name, value := range params {
		path = strings.ReplaceAll(path, "{"+name+"}", url.PathEscape(value))
	}
	target := c.baseURL + path
	if q := encodeQuery(query); q != "" {
		target += "?" + q
	}
	var payload []byte
	contentType := ""
	switch b := body.(type) {
	case nil:
	case []byte:
		payload, contentType = b, "application/octet-stream"
	default:
		encoded, err := json.Marshal(b)
		if err != nil {
			return nil, fmt.Errorf("postyaps: encoding body: %w", err)
		}
		payload, contentType = encoded, "application/json"
	}
	key := ""
	if keyed {
		key = o.idempotencyKey
		if key == "" {
			key = newUUID()
		}
	}
	safe := method == http.MethodGet || method == http.MethodHead || key != ""

	for attempt := 0; ; attempt++ {
		backoff := time.Duration(math.Min(8000, 500*math.Pow(2, float64(attempt)))*(0.5+mrand.Float64()/2)) * time.Millisecond
		req, err := http.NewRequestWithContext(ctx, method, target, bytes.NewReader(payload))
		if err != nil {
			return nil, err
		}
		req.Header.Set("Authorization", "Bearer "+c.apiKey)
		req.Header.Set("Accept", "application/json")
		req.Header.Set("User-Agent", "post-yaps-go/"+Version)
		if contentType != "" {
			req.Header.Set("Content-Type", contentType)
		}
		if key != "" {
			req.Header.Set("Idempotency-Key", key)
		}
		res, err := c.httpClient.Do(req)
		if err != nil {
			if !safe || attempt >= c.maxRetries || ctx.Err() != nil {
				return nil, err
			}
			if err := sleep(ctx, backoff); err != nil {
				return nil, err
			}
			continue
		}
		data, readErr := io.ReadAll(res.Body)
		res.Body.Close()
		if readErr != nil {
			return nil, readErr
		}
		if res.StatusCode < 400 {
			return data, nil
		}
		retryAfter := time.Duration(-1)
		if seconds, err := strconv.ParseFloat(res.Header.Get("Retry-After"), 64); err == nil && seconds >= 0 {
			retryAfter = time.Duration(seconds * float64(time.Second))
		}
		retryable := res.StatusCode == 429 || (res.StatusCode >= 500 && res.StatusCode != 501)
		wait := backoff
		if retryAfter >= 0 {
			wait = retryAfter
		}
		if safe && retryable && attempt < c.maxRetries && wait <= c.maxRetryDelay {
			if err := sleep(ctx, wait); err != nil {
				return nil, err
			}
			continue
		}
		apiErr := &Error{StatusCode: res.StatusCode, Message: fmt.Sprintf("Post Yaps returned HTTP %d.", res.StatusCode), IdempotencyKey: key, Body: data}
		if retryAfter >= 0 {
			apiErr.RetryAfter = retryAfter
		}
		var parsed struct {
			Error  string `json:"error"`
			Issues []any  `json:"issues"`
		}
		if json.Unmarshal(data, &parsed) == nil && parsed.Error != "" {
			apiErr.Message, apiErr.Issues = parsed.Error, parsed.Issues
		}
		return nil, apiErr
	}
}

func sleep(ctx context.Context, d time.Duration) error {
	t := time.NewTimer(d)
	defer t.Stop()
	select {
	case <-ctx.Done():
		return ctx.Err()
	case <-t.C:
		return nil
	}
}

// Upload sends a file in one call: it starts a multipart upload, sends each
// part and completes it. details needs mime, width and height (and duration
// for video/mp4); bytes is filled in for you.
func (m *MediaService) Upload(ctx context.Context, data []byte, details map[string]any) (Result, error) {
	body := map[string]any{"bytes": len(data)}
	for k, v := range details {
		body[k] = v
	}
	started, err := m.StartUpload(ctx, body)
	if err != nil {
		return nil, err
	}
	id, _ := started["id"].(string)
	chunk := len(data)
	if size, ok := started["chunkSize"].(float64); ok && size > 0 {
		chunk = int(size)
	}
	for start, part := 0, 1; start < len(data); start, part = start+chunk, part+1 {
		end := start + chunk
		if end > len(data) {
			end = len(data)
		}
		if _, err := m.UploadPart(ctx, id, strconv.Itoa(part), data[start:end]); err != nil {
			return nil, err
		}
	}
	return m.CompleteUpload(ctx, id)
}
