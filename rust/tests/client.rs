use std::sync::{Arc, Mutex};
use std::time::Duration;

use post_yaps::{verify_webhook_at, Client, Error};
use serde_json::json;
use tokio::io::{AsyncReadExt, AsyncWriteExt};
use tokio::net::TcpListener;

#[derive(Debug, Clone)]
struct Seen {
    request_line: String,
    headers: String,
    body: String,
}

/// A tiny HTTP server that answers with scripted responses, one connection each.
async fn server(responses: Vec<(u16, &'static str, &'static str)>) -> (Client, Arc<Mutex<Vec<Seen>>>) {
    let listener = TcpListener::bind("127.0.0.1:0").await.unwrap();
    let addr = listener.local_addr().unwrap();
    let seen = Arc::new(Mutex::new(Vec::new()));
    let log = seen.clone();
    tokio::spawn(async move {
        for (status, extra, body) in responses {
            let (mut socket, _) = listener.accept().await.unwrap();
            let mut buffer = Vec::new();
            let mut chunk = [0u8; 4096];
            loop {
                let n = socket.read(&mut chunk).await.unwrap();
                buffer.extend_from_slice(&chunk[..n]);
                let text = String::from_utf8_lossy(&buffer).to_string();
                if let Some(end) = text.find("\r\n\r\n") {
                    let length = text[..end].lines().find_map(|l| l.to_lowercase().strip_prefix("content-length:").map(|v| v.trim().parse::<usize>().unwrap())).unwrap_or(0);
                    if buffer.len() >= end + 4 + length {
                        let head = &text[..end];
                        log.lock().unwrap().push(Seen {
                            request_line: head.lines().next().unwrap().to_string(),
                            headers: head.to_lowercase(),
                            body: text[end + 4..end + 4 + length].to_string(),
                        });
                        break;
                    }
                }
                if n == 0 {
                    break;
                }
            }
            let response = format!("HTTP/1.1 {status} X\r\ncontent-type: application/json\r\ncontent-length: {}\r\nconnection: close\r\n{extra}\r\n{body}", body.len());
            socket.write_all(response.as_bytes()).await.unwrap();
        }
    });
    let client = Client::new("mill_test").with_base_url(format!("http://{addr}/v1")).with_max_retry_delay(Duration::from_millis(50));
    (client, seen)
}

fn header(seen: &Seen, name: &str) -> String {
    seen.headers.lines().find_map(|l| l.strip_prefix(&format!("{name}: ")).map(str::to_string)).unwrap_or_default()
}

#[tokio::test]
async fn keyed_write_reuses_its_key_when_retrying_a_rate_limit() {
    let (client, seen) = server(vec![(429, "retry-after: 0\r\n", r#"{"error":"slow down"}"#), (201, "", r#"{"post":{"id":"p1","revision":1},"issues":[]}"#)]).await;
    let draft = client.posts().quick(&json!({"caption": "hi", "channelIds": ["c1"]}), None).await.unwrap();
    assert_eq!(draft["post"]["id"], "p1");
    let seen = seen.lock().unwrap().clone();
    assert_eq!(seen.len(), 2);
    assert!(!header(&seen[0], "idempotency-key").is_empty());
    assert_eq!(header(&seen[0], "idempotency-key"), header(&seen[1], "idempotency-key"));
    assert_eq!(seen[0].request_line, "POST /v1/posts/quick HTTP/1.1");
    assert_eq!(header(&seen[0], "authorization"), "bearer mill_test");
    assert_eq!(seen[0].body, r#"{"caption":"hi","channelIds":["c1"]}"#);
}

#[tokio::test]
async fn unkeyed_write_is_not_retried_and_errors_carry_details() {
    let (client, seen) = server(vec![(503, "", r#"{"error":"try later","issues":[{"code":"x"}]}"#)]).await;
    match client.captions().assist(&json!({"prompt": "hi"})).await {
        Err(Error::Api { status, message, issues, .. }) => assert_eq!((status, message.as_str(), issues.len()), (503, "try later", 1)),
        other => panic!("unexpected {other:?}"),
    }
    assert_eq!(seen.lock().unwrap().len(), 1);
}

#[tokio::test]
async fn path_and_query_encoding() {
    let (client, seen) = server(vec![(200, "", "{}"), (200, "", "{}")]).await;
    client.setup().connect_link(Some(&json!({"platforms": ["tiktok", "x"]}))).await.unwrap();
    client.posts().get("a/b").await.unwrap();
    let seen = seen.lock().unwrap().clone();
    assert_eq!(seen[0].request_line, "GET /v1/setup/connect?platforms=tiktok%2Cx HTTP/1.1");
    assert_eq!(seen[1].request_line, "GET /v1/posts/a%2Fb HTTP/1.1");
}

#[test]
fn verifies_webhooks() {
    let body = br#"{"type":"webhook.test","createdAt":"2026-12-11T00:00:00Z","data":{"message":"hello"}}"#;
    let signature = "v1=a804b8c725d5918c2e00a97db149de56db6c72cb407d4e383c5bf14b638f5d88";
    let event = verify_webhook_at(body, "1765411200", signature, "whsec_test_secret", 300, 1765411210).unwrap();
    assert_eq!(event["data"]["message"], "hello");
    let mut tampered = body.to_vec();
    tampered.push(b' ');
    assert!(verify_webhook_at(&tampered, "1765411200", signature, "whsec_test_secret", 300, 1765411210).is_err());
    assert!(verify_webhook_at(body, "1765411200", signature, "whsec_test_secret", 300, 1765411200 + 3600).is_err());
}
