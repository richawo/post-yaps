# Post Yaps PHP SDK: social media API for AI agents

**Post Yaps is a social media API and scheduler for AI agents.** Draft, schedule and publish posts to TikTok, Instagram, LinkedIn, X (Twitter), YouTube, Facebook Pages, Pinterest, Bluesky, Mastodon, Discord and Telegram through one API, with per-account captions, carousels, owner review and idempotent retries.

This package is the official PHP SDK. PHP 8.1+, no dependencies beyond the cURL and JSON extensions. Docs: https://post.yaps.ai/docs/ · API reference: https://post.yaps.ai/docs/reference/

```bash
composer require yaps/post-yaps
```

```php
$postYaps = new PostYaps\Client(); // reads POST_YAPS_API_KEY

$channels = $postYaps->channels->list()['channels'];
$draft = $postYaps->posts->quick([
    'caption' => 'Dark mode is here.',
    'channelIds' => [$channels[0]['id']],
    'scheduledAt' => '2026-12-20T09:00:00Z',
]);

if ($draft['issues'] === []) {
    // Scheduling publishes to real accounts. Get the user's explicit approval first.
    $postYaps->posts->schedule($draft['post']['id'], ['revision' => $draft['post']['revision']]);
}
```

Create a key in Post Yaps under **Settings → Automation access**.

Every operation in the [API reference](https://post.yaps.ai/docs/reference/) has a method, grouped
the same way as the other official clients: `$client->posts->quick()`, `$client->media->fromUrl()`,
`$client->webhooks->create()` and so on. Results are decoded JSON arrays.

## Retries and idempotency

Calls that create or schedule send a fresh `Idempotency-Key`. The client retries rate limits
(honouring `Retry-After`), server errors and network failures only for reads and those keyed calls,
reusing the key so the server returns the original result instead of creating a duplicate. Failures
throw `PostYaps\PostYapsException` with `status`, `getMessage()`, `issues` and `idempotencyKey`;
pass that key back to retry a call whose outcome you did not see.

## Uploads and webhooks

```php
$media = $postYaps->upload(file_get_contents('slide.png'), ['mime' => 'image/png', 'width' => 1080, 'height' => 1920]);

$event = PostYaps\Webhook::verify(file_get_contents('php://input'), getallheaders(), getenv('POST_YAPS_WEBHOOK_SECRET'));
```

MIT licensed. Part of [richawo/post-yaps](https://github.com/richawo/post-yaps).
