<?php

declare(strict_types=1);

namespace PostYaps;

/**
 * The official PHP client for the Post Yaps API.
 *
 *     $postYaps = new PostYaps\Client(); // reads POST_YAPS_API_KEY
 *     $channels = $postYaps->channels->list();
 *     $draft = $postYaps->posts->quick(['caption' => 'Dark mode is here.', 'channelIds' => [$id]]);
 *
 * Calls that create or schedule send an Idempotency-Key, and retries reuse it,
 * so a lost response never creates a duplicate.
 */
final class Client
{
    use Resources;

    public const VERSION = '0.1.0';
    public const DEFAULT_BASE_URL = 'https://post.yaps.ai/api/v1';

    private string $apiKey;
    private string $baseUrl;
    /** @var callable(string, string, array<string, string>, ?string): array{0: int, 1: array<string, string>, 2: string} */
    private $transport;

    /**
     * @param callable|null $transport fn(string $method, string $url, array $headers, ?string $body): [int $status, array $headers, string $body].
     *                                 Headers in the result use lower-case names. Defaults to cURL.
     */
    public function __construct(
        ?string $apiKey = null,
        string $baseUrl = self::DEFAULT_BASE_URL,
        private readonly int $maxRetries = 2,
        private readonly float $maxRetryDelay = 60.0,
        private readonly int $timeout = 60,
        ?callable $transport = null,
    ) {
        $key = $apiKey ?? (getenv('POST_YAPS_API_KEY') ?: null);
        if ($key === null || $key === '') {
            throw new \InvalidArgumentException('Pass an API key or set POST_YAPS_API_KEY. Create one in Post Yaps under Settings, Automation access.');
        }
        $this->apiKey = $key;
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->transport = $transport ?? $this->curl(...);
        $this->initResources();
    }

    /**
     * Calls any operation. Prefer the resource methods, such as $client->posts->quick().
     *
     * @param array<string, string> $path
     * @param array<string, mixed> $query
     * @return ($raw is true ? string : array<mixed>)
     */
    public function request(string $method, string $template, array $path = [], array|object|string|null $body = null, array $query = [], bool $keyed = false, ?string $idempotencyKey = null, bool $raw = false): array|string
    {
        $url = $this->baseUrl . preg_replace_callback('/\{(\w+)\}/', fn ($m) => rawurlencode((string) $path[$m[1]]), $template);
        $query = array_filter(array_map(fn ($v) => is_array($v) ? implode(',', $v) : (is_bool($v) ? ($v ? 'true' : 'false') : $v), $query), fn ($v) => $v !== null);
        if ($query) {
            $url .= '?' . http_build_query($query, '', '&', PHP_QUERY_RFC3986);
        }
        $headers = ['Authorization' => 'Bearer ' . $this->apiKey, 'Accept' => 'application/json', 'User-Agent' => 'post-yaps-php/' . self::VERSION];
        $payload = null;
        if (is_string($body)) {
            $payload = $body;
            $headers['Content-Type'] = 'application/octet-stream';
        } elseif ($body !== null) {
            $payload = json_encode($body, JSON_THROW_ON_ERROR | JSON_UNESCAPED_SLASHES);
            $headers['Content-Type'] = 'application/json';
        }
        $key = $keyed ? ($idempotencyKey ?? self::uuid()) : null;
        if ($key !== null) {
            $headers['Idempotency-Key'] = $key;
        }
        // Only reads and keyed writes are safe to repeat: the server replays a keyed write's original result.
        $safe = $method === 'GET' || $method === 'HEAD' || $key !== null;

        for ($attempt = 0; ; $attempt++) {
            $backoff = min(8.0, 0.5 * 2 ** $attempt) * (0.5 + mt_rand() / mt_getrandmax() / 2);
            try {
                [$status, $responseHeaders, $text] = ($this->transport)($method, $url, $headers, $payload);
            } catch (\RuntimeException $error) {
                if (!$safe || $attempt >= $this->maxRetries) {
                    throw $error;
                }
                usleep((int) ($backoff * 1_000_000));
                continue;
            }
            if ($status < 400) {
                if ($raw) {
                    return $text;
                }
                return $text === '' ? [] : json_decode($text, true, 512, JSON_THROW_ON_ERROR);
            }
            $retryAfter = isset($responseHeaders['retry-after']) && is_numeric($responseHeaders['retry-after']) ? (float) $responseHeaders['retry-after'] : null;
            $retryable = $status === 429 || ($status >= 500 && $status !== 501);
            $wait = $retryAfter ?? $backoff;
            if ($safe && $retryable && $attempt < $this->maxRetries && $wait <= $this->maxRetryDelay) {
                usleep((int) ($wait * 1_000_000));
                continue;
            }
            $decoded = json_decode($text, true);
            throw new PostYapsException($status, is_array($decoded) ? $decoded : null, $retryAfter, $key);
        }
    }

    /**
     * Uploads a file in one call: starts a multipart upload, sends each part and completes it.
     *
     * @param array<string, mixed> $details mime, width and height (and duration for video/mp4)
     * @return array<mixed>
     */
    public function upload(string $data, array $details): array
    {
        $started = $this->media->startUpload(['bytes' => strlen($data)] + $details);
        $size = max(1, (int) ($started['chunkSize'] ?? strlen($data)));
        foreach (str_split($data, $size) as $index => $part) {
            $this->media->uploadPart($started['id'], (string) ($index + 1), $part);
        }
        return $this->media->completeUpload($started['id']);
    }

    private static function uuid(): string
    {
        $bytes = random_bytes(16);
        $bytes[6] = chr(ord($bytes[6]) & 0x0f | 0x40);
        $bytes[8] = chr(ord($bytes[8]) & 0x3f | 0x80);
        return vsprintf('%s%s-%s-%s-%s-%s%s%s', str_split(bin2hex($bytes), 4));
    }

    /** @return array{0: int, 1: array<string, string>, 2: string} */
    private function curl(string $method, string $url, array $headers, ?string $body): array
    {
        $handle = curl_init($url);
        $responseHeaders = [];
        curl_setopt_array($handle, [
            CURLOPT_CUSTOMREQUEST => $method,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT => $this->timeout,
            CURLOPT_HTTPHEADER => array_map(fn ($k, $v) => "$k: $v", array_keys($headers), $headers),
            CURLOPT_HEADERFUNCTION => function ($_, string $line) use (&$responseHeaders) {
                if (str_contains($line, ':')) {
                    [$name, $value] = explode(':', $line, 2);
                    $responseHeaders[strtolower(trim($name))] = trim($value);
                }
                return strlen($line);
            },
        ]);
        if ($body !== null) {
            curl_setopt($handle, CURLOPT_POSTFIELDS, $body);
        }
        $text = curl_exec($handle);
        if ($text === false) {
            $message = curl_error($handle);
            throw new \RuntimeException("Post Yaps request failed: $message");
        }
        return [(int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE), $responseHeaders, (string) $text];
    }
}
