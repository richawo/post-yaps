# Post Yaps for Go

The official Go client for the [Post Yaps API](https://post.yaps.ai/docs/): draft, schedule and
publish social posts to LinkedIn, X, TikTok, Instagram, Pinterest, YouTube and more. Standard library
only. Go 1.22+.

```bash
go get github.com/richawo/post-yaps/go
```

```go
import postyaps "github.com/richawo/post-yaps/go"

client, err := postyaps.NewClient("") // reads POST_YAPS_API_KEY
if err != nil {
	log.Fatal(err)
}
ctx := context.Background()

channels, _ := client.Channels.List(ctx)
first := channels["channels"].([]any)[0].(map[string]any)["id"].(string)

draft, err := client.Posts.Quick(ctx, map[string]any{
	"caption":     "Dark mode is here.",
	"channelIds":  []string{first},
	"scheduledAt": "2026-12-20T09:00:00Z",
})

// Scheduling publishes to real accounts. Get the user's explicit approval first.
post := draft["post"].(map[string]any)
_, err = client.Posts.Schedule(ctx, post["id"].(string), map[string]any{"revision": post["revision"]})
```

Create a key in Post Yaps under **Settings → Automation access**.

Every operation in the [API reference](https://post.yaps.ai/docs/reference/) has a method, grouped
the same way as the other official clients: `client.Posts.Quick`, `client.Media.FromUrl`,
`client.Webhooks.Create` and so on. Methods return `postyaps.Result` (a decoded JSON object). To
decode into your own types, use `client.Do(ctx, "GET", "/posts", nil, nil, &out)`.

## Retries and idempotency

Calls that create or schedule send a fresh `Idempotency-Key`. The client retries rate limits
(honouring `Retry-After`), server errors and network failures only for reads and those keyed calls,
reusing the key so the server returns the original result instead of creating a duplicate. Pass
`postyaps.WithIdempotencyKey(err.IdempotencyKey)` to retry a call whose outcome you did not see.
Errors are `*postyaps.Error` with `StatusCode`, `Message` and `Issues`.

## Uploads and webhooks

```go
media, err := client.Media.Upload(ctx, data, map[string]any{"mime": "image/png", "width": 1080, "height": 1920})

event, err := postyaps.VerifyWebhook(rawBody, r.Header, os.Getenv("POST_YAPS_WEBHOOK_SECRET"), 0)
```

MIT licensed. Part of [richawo/post-yaps](https://github.com/richawo/post-yaps).
