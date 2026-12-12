# Post Yaps Python SDK: social media API for AI agents

**Post Yaps is a social media API and scheduler for AI agents.** Draft, schedule and publish posts to TikTok, Instagram, LinkedIn, X (Twitter), YouTube, Facebook Pages, Pinterest, Bluesky, Mastodon, Discord and Telegram through one API, with per-account captions, carousels, owner review and idempotent retries.

This package is the official Python SDK, for Python 3.11+. Docs: https://post.yaps.ai/docs/ · API reference: https://post.yaps.ai/docs/reference/

```bash
pip install post-yaps
```

```python
from post_yaps import PostYaps

client = PostYaps()  # reads POST_YAPS_API_KEY

channels = client.channels.list().channels
draft = client.posts.quick({
    "caption": "Dark mode is here.",
    "channelIds": [channels[0].id],
    "scheduledAt": "2026-11-03T09:00:00Z",
})

if not draft.issues:
    # Scheduling publishes to real accounts. Get the user's explicit approval first.
    client.posts.schedule(draft.post.id, revision=draft.post.revision)
```

Create a key in Post Yaps under **Settings → Automation access**. Request bodies are plain dicts with the API's field names. Responses that the contract types come back as models with snake_case attributes (`draft.next_steps`). The rest come back as dicts.

## Retries and idempotency

Calls that create or schedule (`posts.quick`, `posts.create`, `posts.schedule`, `posts.plan` and the batch versions) send a fresh `Idempotency-Key` automatically. The client retries rate limits (honouring `Retry-After`), server errors and network failures only for reads and for these keyed calls, reusing the same key so the server returns the original result instead of creating a duplicate. Calls that spend quota, such as `captions.assist` and `media.generate`, are never retried automatically.

```python
from post_yaps import PostYapsError

try:
    client.posts.schedule(post_id, revision=revision)
except PostYapsError as error:
    print(error.status, error.message, error.issues, error.idempotency_key)
```

## Webhooks

```python
from post_yaps import verify_webhook

# Flask
event = verify_webhook(request.get_data(), request.headers, os.environ["POST_YAPS_WEBHOOK_SECRET"])
if event["type"] == "delivery.published":
    print(event["data"]["remoteUrl"])
```

`verify_webhook` checks the `Post-Yaps-Signature` HMAC and rejects timestamps more than five minutes old. Delivery is at least once, so deduplicate on the `Post-Yaps-Delivery` header.

## Everything else

Each resource (`workspace`, `channels`, `posts`, `deliveries`, `reviews`, `rhythms`, `posting_queue`, `media`, `stock`, `captions`, `insights`, `progress`, `webhooks`) mirrors the [API reference](https://post.yaps.ai/docs/reference/). `media.upload(data, mime=..., width=..., height=...)` runs the whole multipart upload. For async code, call the generated functions in `post_yaps.generated.api.default` with `client.raw`.

This client is generated from the [OpenAPI contract](https://post.yaps.ai/api/v1/openapi.json). Versions stay `0.x` while response types are still being added to every operation.
