# Post Yaps Rust SDK: social media API for AI agents

**Post Yaps is a social media API and scheduler for AI agents.** Draft, schedule and publish posts to TikTok, Instagram, LinkedIn, X (Twitter), YouTube, Facebook Pages, Pinterest, Bluesky, Mastodon, Discord and Telegram through one API, with per-account captions, carousels, owner review and idempotent retries.

This crate is the official async Rust SDK, built on reqwest with rustls. Docs: https://post.yaps.ai/docs/ · API reference: https://post.yaps.ai/docs/reference/

```bash
cargo add post-yaps serde_json
```

```rust
use serde_json::json;

let client = post_yaps::Client::from_env()?; // reads POST_YAPS_API_KEY

let channels = client.channels().list().await?;
let draft = client
    .posts()
    .quick(&json!({
        "caption": "Dark mode is here.",
        "channelIds": [channels["channels"][0]["id"]],
        "scheduledAt": "2026-12-20T09:00:00Z",
    }), None)
    .await?;

if draft["issues"].as_array().is_some_and(|issues| issues.is_empty()) {
    // Scheduling publishes to real accounts. Get the user's explicit approval first.
    let id = draft["post"]["id"].as_str().unwrap();
    client.posts().schedule(id, &json!({ "revision": draft["post"]["revision"] }), None).await?;
}
```

Create a key in Post Yaps under **Settings → Automation access**.

Every operation in the [API reference](https://post.yaps.ai/docs/reference/) has a method, grouped
the same way as the other official clients: `client.posts().quick(..)`, `client.media().from_url(..)`,
`client.webhooks().create(..)` and so on. Results are `serde_json::Value`.

## Retries and idempotency

Calls that create or schedule send a fresh `Idempotency-Key` (pass `Some(key)` to choose it). The
client retries rate limits (honouring `Retry-After`), server errors and network failures only for
reads and those keyed calls, reusing the key so the server returns the original result instead of
creating a duplicate. Failures are `post_yaps::Error::Api { status, message, issues, idempotency_key, .. }`.

## Uploads and webhooks

```rust
let media = client.upload(std::fs::read("slide.png")?, &json!({"mime": "image/png", "width": 1080, "height": 1920})).await?;

let event = post_yaps::verify_webhook(&raw_body, timestamp_header, signature_header, &secret, 300)?;
```

MIT licensed. Part of [richawo/post-yaps](https://github.com/richawo/post-yaps).
