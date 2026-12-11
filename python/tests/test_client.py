import hashlib
import hmac
import json

import httpx
import pytest

from post_yaps import PostYaps, PostYapsError, WebhookVerificationError, verify_webhook
from post_yaps.generated.models import QuickPostResult

POST = {"id": "p", "revision": 1, "state": "draft", "title": "", "caption": "Hello", "mediaIds": [], "targets": [], "timezone": "UTC", "scheduledAt": None, "createdAt": 1, "updatedAt": 1}


def fake_api(*responses: httpx.Response):
    """A client whose transport records each request and answers from a queue."""
    queue, seen = list(responses), []

    def handle(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return queue.pop(0)

    return seen, PostYaps("mill_test", base_url="https://api.invalid/v1", transport=httpx.MockTransport(handle), max_retry_delay=0.05)


def test_keyed_writes_reuse_one_idempotency_key_across_a_rate_limit_retry():
    seen, client = fake_api(httpx.Response(429, json={"error": "Slow down."}, headers={"Retry-After": "0"}), httpx.Response(201, json={"post": POST, "issues": [], "nextSteps": ["Ready."]}))
    result = client.posts.quick({"caption": "Hello", "channelIds": ["c"]})
    assert isinstance(result, QuickPostResult) and result.post.id == "p" and result.next_steps == ["Ready."]
    keys = [request.headers["idempotency-key"] for request in seen]
    assert len(keys) == 2 and keys[0] == keys[1] and len(keys[0]) == 36
    assert seen[0].headers["authorization"] == "Bearer mill_test"
    assert str(seen[0].url) == "https://api.invalid/v1/posts/quick" and json.loads(seen[0].content) == {"caption": "Hello", "channelIds": ["c"]}


def test_unkeyed_writes_are_not_retried_and_errors_carry_status_issues_and_key():
    seen, client = fake_api(httpx.Response(503, json={"error": "Try again later."}), httpx.Response(200, json={}))
    with pytest.raises(PostYapsError) as caught:
        client.captions.assist({"mode": "draft", "brief": "Launch"})
    assert caught.value.status == 503 and caught.value.message == "Try again later." and len(seen) == 1

    issues = [{"channelId": "", "message": "Request owner review and get this saved revision approved before scheduling."}]
    _, client = fake_api(httpx.Response(422, json={"error": "Resolve the checks.", "issues": issues}))
    with pytest.raises(PostYapsError) as caught:
        client.posts.schedule("p", revision=2, idempotency_key="11111111-1111-4111-8111-111111111111")
    assert caught.value.issues == issues and caught.value.idempotency_key == "11111111-1111-4111-8111-111111111111"


def test_verify_webhook_matches_the_server_signature_and_rejects_tampering_and_stale_timestamps():
    secret, timestamp = "whsec_test", "1792750000"
    body = json.dumps({"type": "webhook.test", "createdAt": "2026-10-23T10:00:00.000Z", "data": {"message": "hi"}}).encode()
    headers = {"Post-Yaps-Timestamp": timestamp, "Post-Yaps-Signature": "v1=" + hmac.new(secret.encode(), timestamp.encode() + b"." + body, hashlib.sha256).hexdigest()}
    assert verify_webhook(body, headers, secret, now=int(timestamp))["data"] == {"message": "hi"}
    with pytest.raises(WebhookVerificationError):
        verify_webhook(body.replace(b"hi", b"hey"), headers, secret, now=int(timestamp))
    with pytest.raises(WebhookVerificationError, match="tolerance"):
        verify_webhook(body, headers, secret, now=int(timestamp) + 301)
