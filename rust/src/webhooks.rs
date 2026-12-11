use hmac::{Hmac, KeyInit, Mac};
use serde_json::Value;
use sha2::Sha256;

/// A webhook delivery that could not be trusted.
#[derive(Debug)]
pub struct WebhookError(pub String);

impl std::fmt::Display for WebhookError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str(&self.0)
    }
}

impl std::error::Error for WebhookError {}

/// Checks `Post-Yaps-Signature` (`v1=` plus the hex HMAC-SHA256 of `<timestamp>.<raw body>`,
/// keyed with the whole `whsec_` secret) and rejects timestamps more than `tolerance_seconds`
/// away, then returns the event (`type`, `createdAt`, `data`). Pass the raw body exactly as
/// received. Delivery is at least once, so deduplicate on the `Post-Yaps-Delivery` header.
pub fn verify_webhook(raw_body: &[u8], timestamp: &str, signature: &str, secret: &str, tolerance_seconds: u64) -> Result<Value, WebhookError> {
    let now = std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).map(|d| d.as_secs()).unwrap_or(0);
    verify_webhook_at(raw_body, timestamp, signature, secret, tolerance_seconds, now)
}

/// [`verify_webhook`] at a given Unix time, for tests.
pub fn verify_webhook_at(raw_body: &[u8], timestamp: &str, signature: &str, secret: &str, tolerance_seconds: u64, now: u64) -> Result<Value, WebhookError> {
    let sent: u64 = timestamp
        .parse()
        .ok()
        .filter(|_| !timestamp.is_empty() && timestamp.bytes().all(|b| b.is_ascii_digit()))
        .ok_or_else(|| WebhookError("Missing or invalid Post-Yaps-Timestamp header.".into()))?;
    if now.abs_diff(sent) > tolerance_seconds {
        return Err(WebhookError("The webhook timestamp is outside the allowed tolerance.".into()));
    }
    let given = signature.strip_prefix("v1=").and_then(|hex_part| hex::decode(hex_part).ok()).ok_or_else(|| WebhookError("The webhook signature does not match.".into()))?;
    let mut mac = Hmac::<Sha256>::new_from_slice(secret.as_bytes()).map_err(|_| WebhookError("Invalid webhook secret.".into()))?;
    mac.update(timestamp.as_bytes());
    mac.update(b".");
    mac.update(raw_body);
    mac.verify_slice(&given).map_err(|_| WebhookError("The webhook signature does not match.".into()))?;
    serde_json::from_slice(raw_body).map_err(|e| WebhookError(format!("The webhook body is not JSON: {e}")))
}
