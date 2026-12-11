package postyaps

import (
	"context"
	"errors"
	"io"
	"net/http"
	"net/http/httptest"
	"sync"
	"testing"
	"time"
)

type seen struct {
	method, path, key, auth, body string
}

func server(t *testing.T, handler func(n int, w http.ResponseWriter)) (*Client, *[]seen) {
	var mu sync.Mutex
	var requests []seen
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		body, _ := io.ReadAll(r.Body)
		mu.Lock()
		requests = append(requests, seen{r.Method, r.URL.RequestURI(), r.Header.Get("Idempotency-Key"), r.Header.Get("Authorization"), string(body)})
		n := len(requests)
		mu.Unlock()
		handler(n, w)
	}))
	t.Cleanup(srv.Close)
	c, err := NewClient("mill_test", WithBaseURL(srv.URL+"/v1"), WithMaxRetryDelay(50*time.Millisecond))
	if err != nil {
		t.Fatal(err)
	}
	return c, &requests
}

func TestKeyedWriteReusesItsKeyWhenRetryingARateLimit(t *testing.T) {
	c, requests := server(t, func(n int, w http.ResponseWriter) {
		if n == 1 {
			w.Header().Set("Retry-After", "0")
			w.WriteHeader(429)
			w.Write([]byte(`{"error":"slow down"}`))
			return
		}
		w.WriteHeader(201)
		w.Write([]byte(`{"post":{"id":"p1","revision":1},"issues":[]}`))
	})
	out, err := c.Posts.Quick(context.Background(), map[string]any{"caption": "hi", "channelIds": []string{"c1"}})
	if err != nil {
		t.Fatal(err)
	}
	if out["post"].(map[string]any)["id"] != "p1" {
		t.Fatalf("unexpected result %v", out)
	}
	r := *requests
	if len(r) != 2 || r[0].key == "" || r[0].key != r[1].key {
		t.Fatalf("want two requests with one key, got %+v", r)
	}
	if r[0].path != "/v1/posts/quick" || r[0].auth != "Bearer mill_test" || r[0].body != `{"caption":"hi","channelIds":["c1"]}` {
		t.Fatalf("unexpected request %+v", r[0])
	}
}

func TestUnkeyedWriteIsNotRetriedAndErrorsCarryDetails(t *testing.T) {
	c, requests := server(t, func(n int, w http.ResponseWriter) {
		w.WriteHeader(503)
		w.Write([]byte(`{"error":"try later","issues":[{"code":"x"}]}`))
	})
	_, err := c.Captions.Assist(context.Background(), map[string]any{"prompt": "hi"})
	var apiErr *Error
	if !errors.As(err, &apiErr) || apiErr.StatusCode != 503 || apiErr.Message != "try later" || len(apiErr.Issues) != 1 {
		t.Fatalf("unexpected error %v", err)
	}
	if len(*requests) != 1 {
		t.Fatalf("an unkeyed write was retried: %d requests", len(*requests))
	}
}

func TestPathAndQueryEncoding(t *testing.T) {
	c, requests := server(t, func(n int, w http.ResponseWriter) { w.Write([]byte(`{}`)) })
	if _, err := c.Setup.ConnectLink(context.Background(), Query{"platforms": []string{"tiktok", "x"}}); err != nil {
		t.Fatal(err)
	}
	if _, err := c.Posts.Get(context.Background(), "a/b"); err != nil {
		t.Fatal(err)
	}
	r := *requests
	if r[0].path != "/v1/setup/connect?platforms=tiktok%2Cx" || r[1].path != "/v1/posts/a%2Fb" {
		t.Fatalf("unexpected paths %q %q", r[0].path, r[1].path)
	}
}

func TestVerifyWebhook(t *testing.T) {
	body := []byte(`{"type":"webhook.test","createdAt":"2026-12-11T00:00:00Z","data":{"message":"hello"}}`)
	headers := http.Header{}
	headers.Set("Post-Yaps-Timestamp", "1765411200")
	headers.Set("Post-Yaps-Signature", "v1=a804b8c725d5918c2e00a97db149de56db6c72cb407d4e383c5bf14b638f5d88")
	now := time.Unix(1765411200+10, 0)
	event, err := verifyWebhookAt(body, headers, "whsec_test_secret", 0, now)
	if err != nil || event.Type != "webhook.test" || event.Data["message"] != "hello" {
		t.Fatalf("valid webhook rejected: %v %v", event, err)
	}
	if _, err := verifyWebhookAt(append(body, ' '), headers, "whsec_test_secret", 0, now); !errors.Is(err, ErrWebhookVerification) {
		t.Fatal("tampered body accepted")
	}
	if _, err := verifyWebhookAt(body, headers, "whsec_test_secret", 0, now.Add(time.Hour)); !errors.Is(err, ErrWebhookVerification) {
		t.Fatal("stale timestamp accepted")
	}
}
