using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using System.Net.Http;
using System.Net.Http.Headers;
using System.Text;
using System.Text.Json;
using System.Threading;
using System.Threading.Tasks;

namespace PostYaps;

/// <summary>
/// The official .NET client for the Post Yaps API. Calls that create or schedule send an
/// Idempotency-Key, and retries reuse it, so a lost response never creates a duplicate.
/// </summary>
public partial class PostYapsClient
{
    /// <summary>The client version, sent in the User-Agent header.</summary>
    public const string Version = "0.1.0";

    /// <summary>The production API.</summary>
    public const string DefaultBaseUrl = "https://post.yaps.ai/api/v1";

    private static readonly JsonSerializerOptions Json = new(JsonSerializerDefaults.Web);
    private readonly string _apiKey;
    private readonly string _baseUrl;
    private readonly HttpClient _http;
    private readonly int _maxRetries;
    private readonly TimeSpan _maxRetryDelay;

    /// <summary>Creates a client. A null key reads POST_YAPS_API_KEY. Create a key in Post Yaps under Settings, Automation access.</summary>
    public PostYapsClient(string? apiKey = null, string baseUrl = DefaultBaseUrl, HttpClient? httpClient = null, int maxRetries = 2, TimeSpan? maxRetryDelay = null)
    {
        _apiKey = apiKey ?? Environment.GetEnvironmentVariable("POST_YAPS_API_KEY")
            ?? throw new ArgumentException("Pass an API key or set POST_YAPS_API_KEY. Create one in Post Yaps under Settings, Automation access.");
        if (_apiKey.Length == 0) throw new ArgumentException("The API key is empty.");
        _baseUrl = baseUrl.TrimEnd('/');
        _http = httpClient ?? new HttpClient { Timeout = TimeSpan.FromSeconds(60) };
        _maxRetries = maxRetries;
        _maxRetryDelay = maxRetryDelay ?? TimeSpan.FromSeconds(60);
        InitResources();
    }

    /// <summary>Calls any endpoint. Prefer the resource methods, such as Posts.QuickAsync.</summary>
    public Task<JsonElement> RequestAsync(string method, string path, object? body = null, object? query = null, string? idempotencyKey = null, CancellationToken cancellationToken = default) =>
        SendAsync(method, path, null, body, query, method is "POST" or "PUT", idempotencyKey, cancellationToken);

    /// <summary>Uploads a file in one call: starts a multipart upload, sends each part and completes it.</summary>
    /// <param name="data">The file.</param>
    /// <param name="mime">image/jpeg, image/png, image/webp or video/mp4.</param>
    /// <param name="width">Width in pixels.</param>
    /// <param name="height">Height in pixels.</param>
    /// <param name="duration">Length in seconds, required for video.</param>
    /// <param name="name">Optional file name.</param>
    /// <param name="cancellationToken">Cancels the upload.</param>
    public async Task<JsonElement> UploadAsync(byte[] data, string mime, int width, int height, double? duration = null, string? name = null, CancellationToken cancellationToken = default)
    {
        var details = new Dictionary<string, object> { ["mime"] = mime, ["bytes"] = data.Length, ["width"] = width, ["height"] = height };
        if (duration is not null) details["duration"] = duration;
        if (name is not null) details["name"] = name;
        var started = await Media.StartUploadAsync(details, cancellationToken).ConfigureAwait(false);
        var id = started.GetProperty("id").GetString()!;
        var size = started.TryGetProperty("chunkSize", out var chunk) && chunk.GetInt32() > 0 ? chunk.GetInt32() : Math.Max(1, data.Length);
        for (int start = 0, part = 1; start < data.Length; start += size, part++)
        {
            await Media.UploadPartAsync(id, part.ToString(CultureInfo.InvariantCulture), data.Skip(start).Take(size).ToArray(), cancellationToken).ConfigureAwait(false);
        }
        return await Media.CompleteUploadAsync(id, cancellationToken).ConfigureAwait(false);
    }

    internal async Task<JsonElement> SendAsync(string method, string template, IDictionary<string, string>? path, object? body, object? query, bool keyed, string? idempotencyKey, CancellationToken cancellationToken)
    {
        var bytes = await SendRawAsync(method, template, path, body, query, keyed, idempotencyKey, cancellationToken).ConfigureAwait(false);
        if (bytes.Length == 0) return JsonDocument.Parse("{}").RootElement.Clone();
        using var document = JsonDocument.Parse(bytes);
        return document.RootElement.Clone();
    }

    internal Task<byte[]> SendBytesAsync(string method, string template, IDictionary<string, string>? path, CancellationToken cancellationToken) =>
        SendRawAsync(method, template, path, null, null, false, null, cancellationToken);

    private static string QueryString(object? query)
    {
        if (query is null) return "";
        using var document = JsonDocument.Parse(JsonSerializer.SerializeToUtf8Bytes(query, Json));
        if (document.RootElement.ValueKind != JsonValueKind.Object) return "";
        var pairs = new List<string>();
        foreach (var property in document.RootElement.EnumerateObject())
        {
            var value = property.Value;
            string? text = value.ValueKind switch
            {
                JsonValueKind.Null or JsonValueKind.Undefined => null,
                JsonValueKind.String => value.GetString(),
                JsonValueKind.Array => string.Join(",", value.EnumerateArray().Select(item => item.ValueKind == JsonValueKind.String ? item.GetString() : item.GetRawText())),
                JsonValueKind.True => "true",
                JsonValueKind.False => "false",
                _ => value.GetRawText(),
            };
            if (text is not null) pairs.Add($"{Uri.EscapeDataString(property.Name)}={Uri.EscapeDataString(text)}");
        }
        return pairs.Count == 0 ? "" : "?" + string.Join("&", pairs);
    }

    // Retries only requests that are safe to repeat: reads, and writes that carry an
    // Idempotency-Key (the server replays the original result).
    private async Task<byte[]> SendRawAsync(string method, string template, IDictionary<string, string>? path, object? body, object? query, bool keyed, string? idempotencyKey, CancellationToken cancellationToken)
    {
        var url = _baseUrl + template;
        if (path is not null)
        {
            foreach (var (name, value) in path) url = url.Replace("{" + name + "}", Uri.EscapeDataString(value));
        }
        url += QueryString(query);
        var key = keyed ? idempotencyKey ?? Guid.NewGuid().ToString() : null;
        var safe = method is "GET" or "HEAD" || key is not null;
        byte[]? payload = null;
        string? contentType = null;
        if (body is byte[] raw)
        {
            payload = raw;
            contentType = "application/octet-stream";
        }
        else if (body is not null)
        {
            payload = JsonSerializer.SerializeToUtf8Bytes(body, Json);
            contentType = "application/json";
        }

        for (var attempt = 0; ; attempt++)
        {
            var backoff = TimeSpan.FromSeconds(Math.Min(8.0, 0.5 * Math.Pow(2, attempt)) * (0.5 + Random.Shared.NextDouble() / 2));
            using var request = new HttpRequestMessage(new HttpMethod(method), url);
            request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", _apiKey);
            request.Headers.Accept.Add(new MediaTypeWithQualityHeaderValue("application/json"));
            request.Headers.UserAgent.ParseAdd($"post-yaps-dotnet/{Version}");
            if (key is not null) request.Headers.Add("Idempotency-Key", key);
            if (payload is not null)
            {
                request.Content = new ByteArrayContent(payload);
                request.Content.Headers.ContentType = new MediaTypeHeaderValue(contentType!);
            }

            HttpResponseMessage response;
            try
            {
                response = await _http.SendAsync(request, cancellationToken).ConfigureAwait(false);
            }
            catch (HttpRequestException) when (safe && attempt < _maxRetries)
            {
                await Task.Delay(backoff, cancellationToken).ConfigureAwait(false);
                continue;
            }

            using (response)
            {
                var bytes = await response.Content.ReadAsByteArrayAsync(cancellationToken).ConfigureAwait(false);
                var status = (int)response.StatusCode;
                if (status < 400) return bytes;
                TimeSpan? retryAfter = response.Headers.TryGetValues("Retry-After", out var values)
                    && double.TryParse(values.FirstOrDefault(), NumberStyles.Float, CultureInfo.InvariantCulture, out var seconds) && seconds >= 0
                    ? TimeSpan.FromSeconds(seconds) : null;
                var retryable = status == 429 || (status >= 500 && status != 501);
                var wait = retryAfter ?? backoff;
                if (safe && retryable && attempt < _maxRetries && wait <= _maxRetryDelay)
                {
                    await Task.Delay(wait, cancellationToken).ConfigureAwait(false);
                    continue;
                }
                JsonElement? parsed = null;
                try
                {
                    using var document = JsonDocument.Parse(bytes);
                    parsed = document.RootElement.Clone();
                }
                catch (JsonException)
                {
                }
                throw new PostYapsException(status, parsed, retryAfter, key);
            }
        }
    }
}

/// <summary>A non-2xx response. Message says what went wrong and what to do next.</summary>
public sealed class PostYapsException : Exception
{
    /// <summary>The HTTP status.</summary>
    public int Status { get; }
    /// <summary>The response body, when it was JSON.</summary>
    public JsonElement? Body { get; }
    /// <summary>Specific problems to fix, when the API listed them.</summary>
    public IReadOnlyList<JsonElement> Issues { get; }
    /// <summary>The wait the server asked for on 429 responses.</summary>
    public TimeSpan? RetryAfter { get; }
    /// <summary>The key the request was sent with. Reuse it to retry safely.</summary>
    public string? IdempotencyKey { get; }

    internal PostYapsException(int status, JsonElement? body, TimeSpan? retryAfter, string? idempotencyKey)
        : base(body is { ValueKind: JsonValueKind.Object } b && b.TryGetProperty("error", out var e) && e.ValueKind == JsonValueKind.String ? e.GetString() : $"Post Yaps returned HTTP {status}.")
    {
        Status = status;
        Body = body;
        RetryAfter = retryAfter;
        IdempotencyKey = idempotencyKey;
        Issues = body is { ValueKind: JsonValueKind.Object } o && o.TryGetProperty("issues", out var issues) && issues.ValueKind == JsonValueKind.Array
            ? issues.EnumerateArray().ToList() : new List<JsonElement>();
    }
}
