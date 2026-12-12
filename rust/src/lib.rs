//! The official Rust SDK for [Post Yaps](https://post.yaps.ai/docs/), a social media API and
//! scheduler for AI agents: draft, schedule and publish posts to TikTok, Instagram, LinkedIn,
//! X (Twitter), YouTube, Facebook Pages, Pinterest, Bluesky, Mastodon, Discord and Telegram.
//!
//! ```no_run
//! # async fn run() -> Result<(), post_yaps::Error> {
//! use serde_json::json;
//!
//! let client = post_yaps::Client::from_env()?; // reads POST_YAPS_API_KEY
//! let channels = client.channels().list().await?;
//! let draft = client
//!     .posts()
//!     .quick(&json!({ "caption": "Dark mode is here.", "channelIds": [channels["channels"][0]["id"]] }), None)
//!     .await?;
//! # Ok(()) }
//! ```
//!
//! Calls that create or schedule send an `Idempotency-Key`, and retries reuse it, so a lost
//! response never creates a duplicate.

mod resources;
mod webhooks;

pub use resources::*;
pub use webhooks::{verify_webhook, verify_webhook_at, WebhookError};

use std::time::Duration;

use serde_json::Value;

/// The client version, sent in the User-Agent header.
pub const VERSION: &str = env!("CARGO_PKG_VERSION");
/// The production API.
pub const DEFAULT_BASE_URL: &str = "https://post.yaps.ai/api/v1";

/// Errors from the client.
#[derive(Debug)]
pub enum Error {
    /// A non-2xx response. `message` says what went wrong and what to do next.
    Api {
        status: u16,
        message: String,
        issues: Vec<Value>,
        body: Option<Value>,
        /// The wait the server asked for on 429 responses.
        retry_after: Option<Duration>,
        /// The key the request was sent with. Reuse it to retry safely.
        idempotency_key: Option<String>,
    },
    /// The request could not be sent or the response could not be read.
    Http(reqwest::Error),
    /// The response was not the JSON expected.
    Decode(serde_json::Error),
    /// The client is missing configuration, such as an API key.
    Config(String),
}

impl std::fmt::Display for Error {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match self {
            Error::Api { status, message, .. } => write!(f, "Post Yaps returned HTTP {status}: {message}"),
            Error::Http(error) => write!(f, "Post Yaps request failed: {error}"),
            Error::Decode(error) => write!(f, "could not decode the Post Yaps response: {error}"),
            Error::Config(message) => f.write_str(message),
        }
    }
}

impl std::error::Error for Error {}

/// Calls the Post Yaps API.
#[derive(Clone, Debug)]
pub struct Client {
    api_key: String,
    base_url: String,
    http: reqwest::Client,
    max_retries: u32,
    max_retry_delay: Duration,
}

impl Client {
    /// Creates a client with an automation key from Post Yaps (Settings, Automation access).
    pub fn new(api_key: impl Into<String>) -> Self {
        Self {
            api_key: api_key.into(),
            base_url: DEFAULT_BASE_URL.to_string(),
            http: reqwest::Client::builder().timeout(Duration::from_secs(60)).build().expect("HTTP client"),
            max_retries: 2,
            max_retry_delay: Duration::from_secs(60),
        }
    }

    /// Creates a client from the `POST_YAPS_API_KEY` environment variable.
    pub fn from_env() -> Result<Self, Error> {
        match std::env::var("POST_YAPS_API_KEY") {
            Ok(key) if !key.is_empty() => Ok(Self::new(key)),
            _ => Err(Error::Config("Set POST_YAPS_API_KEY. Create a key in Post Yaps under Settings, Automation access.".into())),
        }
    }

    /// Points the client at another API base URL.
    pub fn with_base_url(mut self, base_url: impl Into<String>) -> Self {
        self.base_url = base_url.into().trim_end_matches('/').to_string();
        self
    }

    /// How often safe requests are retried. Default 2.
    pub fn with_max_retries(mut self, retries: u32) -> Self {
        self.max_retries = retries;
        self
    }

    /// The longest `Retry-After` the client waits for. Default 60 seconds.
    pub fn with_max_retry_delay(mut self, delay: Duration) -> Self {
        self.max_retry_delay = delay;
        self
    }

    /// Calls any endpoint and returns the decoded JSON. Prefer the resource methods.
    pub async fn request(&self, method: &str, path: &str, body: Option<Value>, query: Option<&Value>, idempotency_key: Option<&str>) -> Result<Value, Error> {
        let keyed = matches!(method, "POST" | "PUT");
        self.call(method, path, &[], body, query, keyed, idempotency_key).await
    }

    /// Uploads a file in one call: starts a multipart upload, sends each part and completes it.
    /// `details` needs `mime`, `width` and `height` (and `duration` for video/mp4).
    pub async fn upload(&self, data: Vec<u8>, details: &Value) -> Result<Value, Error> {
        let mut body = details.clone();
        body["bytes"] = Value::from(data.len());
        let started = self.media().start_upload(&body).await?;
        let id = started["id"].as_str().unwrap_or_default().to_string();
        let size = started["chunkSize"].as_u64().filter(|s| *s > 0).unwrap_or(data.len().max(1) as u64) as usize;
        for (index, part) in data.chunks(size).enumerate() {
            self.media().upload_part(&id, &(index + 1).to_string(), part.to_vec()).await?;
        }
        self.media().complete_upload(&id).await
    }

    #[allow(clippy::too_many_arguments)]
    pub(crate) async fn call(&self, method: &str, template: &str, path: &[(&str, &str)], body: Option<Value>, query: Option<&Value>, keyed: bool, idempotency_key: Option<&str>) -> Result<Value, Error> {
        let payload = match body {
            Some(value) => Some((serde_json::to_vec(&value).map_err(Error::Decode)?, "application/json")),
            None => None,
        };
        let bytes = self.send(method, template, path, payload, query, keyed, idempotency_key).await?;
        if bytes.is_empty() {
            return Ok(Value::Object(Default::default()));
        }
        serde_json::from_slice(&bytes).map_err(Error::Decode)
    }

    pub(crate) async fn call_bytes(&self, method: &str, template: &str, path: &[(&str, &str)]) -> Result<Vec<u8>, Error> {
        self.send(method, template, path, None, None, false, None).await
    }

    pub(crate) async fn call_raw(&self, method: &str, template: &str, path: &[(&str, &str)], data: Vec<u8>) -> Result<Value, Error> {
        let bytes = self.send(method, template, path, Some((data, "application/octet-stream")), None, false, None).await?;
        if bytes.is_empty() {
            return Ok(Value::Object(Default::default()));
        }
        serde_json::from_slice(&bytes).map_err(Error::Decode)
    }

    /// Retries only requests that are safe to repeat: reads, and writes that carry an
    /// Idempotency-Key (the server replays the original result).
    #[allow(clippy::too_many_arguments)]
    async fn send(&self, method: &str, template: &str, path: &[(&str, &str)], payload: Option<(Vec<u8>, &str)>, query: Option<&Value>, keyed: bool, idempotency_key: Option<&str>) -> Result<Vec<u8>, Error> {
        let mut url = self.base_url.clone() + template;
        for (name, value) in path {
            url = url.replace(&format!("{{{name}}}"), &encode(value));
        }
        if let Some(Value::Object(map)) = query {
            let pairs: Vec<String> = map
                .iter()
                .filter(|(_, v)| !v.is_null())
                .map(|(k, v)| {
                    let text = match v {
                        Value::String(s) => s.clone(),
                        Value::Array(items) => items.iter().map(|i| i.as_str().map(str::to_string).unwrap_or_else(|| i.to_string())).collect::<Vec<_>>().join(","),
                        other => other.to_string(),
                    };
                    format!("{}={}", encode(k), encode(&text))
                })
                .collect();
            if !pairs.is_empty() {
                url = format!("{url}?{}", pairs.join("&"));
            }
        }
        let key = if keyed { Some(idempotency_key.map(str::to_string).unwrap_or_else(|| uuid::Uuid::new_v4().to_string())) } else { None };
        let safe = method == "GET" || method == "HEAD" || key.is_some();
        let verb = reqwest::Method::from_bytes(method.as_bytes()).map_err(|_| Error::Config(format!("invalid method {method}")))?;

        let mut attempt: u32 = 0;
        loop {
            let jitter = 0.5 + (uuid::Uuid::new_v4().as_u128() % 1000) as f64 / 2000.0;
            let backoff = Duration::from_secs_f64((0.5 * 2f64.powi(attempt as i32)).min(8.0) * jitter);
            let mut request = self
                .http
                .request(verb.clone(), &url)
                .header("Authorization", format!("Bearer {}", self.api_key))
                .header("Accept", "application/json")
                .header("User-Agent", format!("post-yaps-rust/{VERSION}"));
            if let Some((bytes, content_type)) = &payload {
                request = request.header("Content-Type", *content_type).body(bytes.clone());
            }
            if let Some(key) = &key {
                request = request.header("Idempotency-Key", key);
            }
            let response = match request.send().await {
                Ok(response) => response,
                Err(error) => {
                    if !safe || attempt >= self.max_retries {
                        return Err(Error::Http(error));
                    }
                    tokio::time::sleep(backoff).await;
                    attempt += 1;
                    continue;
                }
            };
            let status = response.status().as_u16();
            let retry_after = response
                .headers()
                .get("retry-after")
                .and_then(|v| v.to_str().ok())
                .and_then(|v| v.trim().parse::<f64>().ok())
                .filter(|s| *s >= 0.0)
                .map(Duration::from_secs_f64);
            let bytes = response.bytes().await.map_err(Error::Http)?.to_vec();
            if status < 400 {
                return Ok(bytes);
            }
            let retryable = status == 429 || (status >= 500 && status != 501);
            let wait = retry_after.unwrap_or(backoff);
            if safe && retryable && attempt < self.max_retries && wait <= self.max_retry_delay {
                tokio::time::sleep(wait).await;
                attempt += 1;
                continue;
            }
            let body: Option<Value> = serde_json::from_slice(&bytes).ok();
            let message = body.as_ref().and_then(|b| b["error"].as_str()).map(str::to_string).unwrap_or_else(|| format!("Post Yaps returned HTTP {status}."));
            let issues = body.as_ref().and_then(|b| b["issues"].as_array()).cloned().unwrap_or_default();
            return Err(Error::Api { status, message, issues, body, retry_after, idempotency_key: key });
        }
    }
}

fn encode(value: &str) -> String {
    value
        .bytes()
        .map(|b| match b {
            b'A'..=b'Z' | b'a'..=b'z' | b'0'..=b'9' | b'-' | b'.' | b'_' | b'~' => (b as char).to_string(),
            _ => format!("%{b:02X}"),
        })
        .collect()
}
