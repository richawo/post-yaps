<?php

declare(strict_types=1);

namespace PostYaps;

final class Webhook
{
    /**
     * Checks Post-Yaps-Signature (v1= plus the hex HMAC-SHA256 of "<timestamp>.<raw body>",
     * keyed with the whole whsec_ secret) and the timestamp, then returns the event
     * (type, createdAt, data). Pass the raw body exactly as received. Delivery is at
     * least once, so deduplicate on the Post-Yaps-Delivery header.
     *
     * @param array<string, string|list<string>> $headers
     * @return array<string, mixed>
     * @throws WebhookVerificationException
     */
    public static function verify(string $rawBody, array $headers, string $secret, int $toleranceSeconds = 300, ?int $now = null): array
    {
        $lower = array_change_key_case($headers, CASE_LOWER);
        $get = fn (string $name) => is_array($lower[$name] ?? null) ? (string) ($lower[$name][0] ?? '') : (string) ($lower[$name] ?? '');
        $timestamp = $get('post-yaps-timestamp');
        if (!ctype_digit($timestamp)) {
            throw new WebhookVerificationException('Missing or invalid Post-Yaps-Timestamp header.');
        }
        if (abs(($now ?? time()) - (int) $timestamp) > $toleranceSeconds) {
            throw new WebhookVerificationException('The webhook timestamp is outside the allowed tolerance.');
        }
        $expected = 'v1=' . hash_hmac('sha256', $timestamp . '.' . $rawBody, $secret);
        if (!hash_equals($expected, $get('post-yaps-signature'))) {
            throw new WebhookVerificationException('The webhook signature does not match.');
        }
        return json_decode($rawBody, true, 512, JSON_THROW_ON_ERROR);
    }
}
