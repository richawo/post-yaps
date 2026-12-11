<?php

// Dependency-free tests: php php/tests/run.php

declare(strict_types=1);

require __DIR__ . '/../../vendor/autoload.php';

use PostYaps\Client;
use PostYaps\PostYapsException;
use PostYaps\Webhook;
use PostYaps\WebhookVerificationException;

$failures = 0;
function check(string $name, bool $ok): void
{
    global $failures;
    echo ($ok ? 'ok   ' : 'FAIL ') . $name . PHP_EOL;
    $failures += $ok ? 0 : 1;
}

function fake(array $responses, array &$seen): callable
{
    return function (string $method, string $url, array $headers, ?string $body) use (&$responses, &$seen) {
        $seen[] = compact('method', 'url', 'headers', 'body');
        return array_shift($responses);
    };
}

$seen = [];
$client = new Client('mill_test', 'https://api.invalid/v1', maxRetryDelay: 0.05, transport: fake([
    [429, ['retry-after' => '0'], '{"error":"slow down"}'],
    [201, [], '{"post":{"id":"p1","revision":1},"issues":[]}'],
], $seen));
$draft = $client->posts->quick(['caption' => 'hi', 'channelIds' => ['c1']]);
check('keyed write returns the decoded result', $draft['post']['id'] === 'p1');
check('keyed write reuses one key across a retry', count($seen) === 2 && $seen[0]['headers']['Idempotency-Key'] === $seen[1]['headers']['Idempotency-Key']);
check('request shape', $seen[0]['method'] === 'POST' && $seen[0]['url'] === 'https://api.invalid/v1/posts/quick'
    && $seen[0]['headers']['Authorization'] === 'Bearer mill_test' && $seen[0]['body'] === '{"caption":"hi","channelIds":["c1"]}');

$seen = [];
$client = new Client('mill_test', 'https://api.invalid/v1', transport: fake([[503, [], '{"error":"try later","issues":[{"code":"x"}]}']], $seen));
try {
    $client->captions->assist(['prompt' => 'hi']);
    check('unkeyed write throws', false);
} catch (PostYapsException $error) {
    check('errors carry status, message and issues', $error->status === 503 && $error->getMessage() === 'try later' && count($error->issues) === 1);
    check('unkeyed write is not retried', count($seen) === 1);
}

$seen = [];
$client = new Client('mill_test', 'https://api.invalid/v1', transport: fake([[200, [], '{}'], [200, [], '{}']], $seen));
$client->setup->connectLink(['platforms' => ['tiktok', 'x']]);
$client->posts->get('a/b');
check('query lists are comma-separated', $seen[0]['url'] === 'https://api.invalid/v1/setup/connect?platforms=tiktok%2Cx');
check('path parameters are escaped', $seen[1]['url'] === 'https://api.invalid/v1/posts/a%2Fb');

$body = '{"type":"webhook.test","createdAt":"2026-12-11T00:00:00Z","data":{"message":"hello"}}';
$headers = ['Post-Yaps-Timestamp' => '1765411200', 'Post-Yaps-Signature' => 'v1=a804b8c725d5918c2e00a97db149de56db6c72cb407d4e383c5bf14b638f5d88'];
check('valid webhook verifies', Webhook::verify($body, $headers, 'whsec_test_secret', now: 1765411210)['data']['message'] === 'hello');
foreach (['tampered body' => [$body . ' ', 1765411210], 'stale timestamp' => [$body, 1765411200 + 3600]] as $name => [$candidate, $now]) {
    try {
        Webhook::verify($candidate, $headers, 'whsec_test_secret', now: $now);
        check("$name is rejected", false);
    } catch (WebhookVerificationException) {
        check("$name is rejected", true);
    }
}

exit($failures === 0 ? 0 : 1);
