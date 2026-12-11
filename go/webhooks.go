package postyaps

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"errors"
	"math"
	"net/http"
	"regexp"
	"strconv"
	"time"
)

// ErrWebhookVerification is returned when a webhook delivery cannot be trusted.
var ErrWebhookVerification = errors.New("postyaps: webhook verification failed")

// WebhookEvent is a verified webhook delivery.
type WebhookEvent struct {
	Type      string         `json:"type"`
	CreatedAt string         `json:"createdAt"`
	Data      map[string]any `json:"data"`
}

var digits = regexp.MustCompile(`^\d+$`)

// VerifyWebhook checks Post-Yaps-Signature (v1= plus the hex HMAC-SHA256 of
// "<timestamp>.<raw body>", keyed with the whole whsec_ secret) and rejects
// timestamps more than tolerance away (0 means five minutes). Pass the raw
// body exactly as received. Delivery is at least once, so deduplicate on the
// Post-Yaps-Delivery header.
func VerifyWebhook(rawBody []byte, headers http.Header, secret string, tolerance time.Duration) (*WebhookEvent, error) {
	return verifyWebhookAt(rawBody, headers, secret, tolerance, time.Now())
}

func verifyWebhookAt(rawBody []byte, headers http.Header, secret string, tolerance time.Duration, now time.Time) (*WebhookEvent, error) {
	if tolerance == 0 {
		tolerance = 5 * time.Minute
	}
	timestamp := headers.Get("Post-Yaps-Timestamp")
	if !digits.MatchString(timestamp) {
		return nil, errors.Join(ErrWebhookVerification, errors.New("missing or invalid Post-Yaps-Timestamp header"))
	}
	seconds, _ := strconv.ParseInt(timestamp, 10, 64)
	if math.Abs(float64(now.Unix()-seconds)) > tolerance.Seconds() {
		return nil, errors.Join(ErrWebhookVerification, errors.New("the webhook timestamp is outside the allowed tolerance"))
	}
	mac := hmac.New(sha256.New, []byte(secret))
	mac.Write([]byte(timestamp + "."))
	mac.Write(rawBody)
	expected := "v1=" + hex.EncodeToString(mac.Sum(nil))
	if !hmac.Equal([]byte(headers.Get("Post-Yaps-Signature")), []byte(expected)) {
		return nil, errors.Join(ErrWebhookVerification, errors.New("the webhook signature does not match"))
	}
	var event WebhookEvent
	if err := json.Unmarshal(rawBody, &event); err != nil {
		return nil, err
	}
	return &event, nil
}
