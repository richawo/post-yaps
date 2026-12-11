<?php

declare(strict_types=1);

namespace PostYaps;

/** A non-2xx response. getMessage() says what went wrong and what to do next. */
final class PostYapsException extends \RuntimeException
{
    /** @var list<array<string, mixed>> */
    public readonly array $issues;

    /**
     * @param array<string, mixed>|null $body
     * @param float|null $retryAfter seconds to wait, from Retry-After on 429 responses
     * @param string|null $idempotencyKey the key the request was sent with; reuse it to retry safely
     */
    public function __construct(
        public readonly int $status,
        public readonly ?array $body,
        public readonly ?float $retryAfter = null,
        public readonly ?string $idempotencyKey = null,
    ) {
        $this->issues = is_array($body['issues'] ?? null) ? $body['issues'] : [];
        parent::__construct(is_string($body['error'] ?? null) ? $body['error'] : "Post Yaps returned HTTP $status.", $status);
    }
}
