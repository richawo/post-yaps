# Post Yaps for PHP

The official PHP client for the [Post Yaps API](https://post.yaps.ai/docs/): draft, schedule and
publish social posts to LinkedIn, X, TikTok, Instagram, Pinterest, YouTube and more. PHP 8.1+, no
dependencies beyond the cURL and JSON extensions.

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
