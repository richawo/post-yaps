using System;
using System.Security.Cryptography;
using System.Text;
using System.Text.Json;

namespace PostYaps;

/// <summary>A webhook delivery that could not be trusted.</summary>
public sealed class WebhookVerificationException : Exception
{
    internal WebhookVerificationException(string message) : base(message) { }
}

/// <summary>Verifies Post Yaps webhook deliveries.</summary>
public static class Webhook
{
    /// <summary>
    /// Checks Post-Yaps-Signature (v1= plus the hex HMAC-SHA256 of "&lt;timestamp&gt;.&lt;raw body&gt;",
    /// keyed with the whole whsec_ secret) and the timestamp, then returns the event (type, createdAt,
    /// data). Pass the raw body exactly as received. Delivery is at least once, so deduplicate on the
    /// Post-Yaps-Delivery header.
    /// </summary>
    public static JsonElement Verify(byte[] rawBody, string? timestamp, string? signature, string secret, int toleranceSeconds = 300, long? now = null)
    {
        if (string.IsNullOrEmpty(timestamp) || !long.TryParse(timestamp, out var sent) || !IsDigits(timestamp))
            throw new WebhookVerificationException("Missing or invalid Post-Yaps-Timestamp header.");
        if (Math.Abs((now ?? DateTimeOffset.UtcNow.ToUnixTimeSeconds()) - sent) > toleranceSeconds)
            throw new WebhookVerificationException("The webhook timestamp is outside the allowed tolerance.");
        using var hmac = new HMACSHA256(Encoding.UTF8.GetBytes(secret));
        var prefix = Encoding.UTF8.GetBytes(timestamp + ".");
        var signed = new byte[prefix.Length + rawBody.Length];
        prefix.CopyTo(signed, 0);
        rawBody.CopyTo(signed, prefix.Length);
        var expected = Encoding.ASCII.GetBytes("v1=" + Convert.ToHexString(hmac.ComputeHash(signed)).ToLowerInvariant());
        var given = Encoding.ASCII.GetBytes(signature ?? "");
        if (!CryptographicOperations.FixedTimeEquals(expected, given))
            throw new WebhookVerificationException("The webhook signature does not match.");
        using var document = JsonDocument.Parse(rawBody);
        return document.RootElement.Clone();
    }

    private static bool IsDigits(string value)
    {
        foreach (var c in value) if (c is < '0' or > '9') return false;
        return true;
    }
}
