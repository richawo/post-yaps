# Post Yaps for Ruby

The official Ruby client for the [Post Yaps API](https://post.yaps.ai/docs/): draft, schedule and
publish social posts to LinkedIn, X, TikTok, Instagram, Pinterest, YouTube and more. Ruby 3.0+, no
dependencies.

```bash
gem install post_yaps
```

```ruby
require "post_yaps"

client = PostYaps::Client.new # reads POST_YAPS_API_KEY

channels = client.channels.list["channels"]
draft = client.posts.quick({
  caption: "Dark mode is here.",
  channelIds: [channels[0]["id"]],
  scheduledAt: "2026-12-20T09:00:00Z"
})

if draft["issues"].empty?
  # Scheduling publishes to real accounts. Get the user's explicit approval first.
  client.posts.schedule(draft["post"]["id"], { revision: draft["post"]["revision"] })
end
```

Create a key in Post Yaps under **Settings → Automation access**.

Every operation in the [API reference](https://post.yaps.ai/docs/reference/) has a method, grouped
the same way as the other official clients: `client.posts.quick`, `client.media.from_url`,
`client.webhooks.create` and so on. Results are parsed JSON hashes.

## Retries and idempotency

Calls that create or schedule send a fresh `Idempotency-Key`. The client retries rate limits
(honouring `Retry-After`), server errors and network failures only for reads and those keyed calls,
reusing the key so the server returns the original result instead of creating a duplicate. Failures
raise `PostYaps::Error` with `status`, `message`, `issues` and `idempotency_key`; pass that key back
as `idempotency_key:` to retry a call whose outcome you did not see.

## Uploads and webhooks

```ruby
media = client.upload(File.binread("slide.png"), { mime: "image/png", width: 1080, height: 1920 })

event = PostYaps.verify_webhook(request.raw_post, request.headers, ENV.fetch("POST_YAPS_WEBHOOK_SECRET"))
```

MIT licensed. Part of [richawo/post-yaps](https://github.com/richawo/post-yaps).
