"""Verify Post Yaps webhook deliveries."""

from __future__ import annotations

import hashlib
import hmac
import json
import time
from typing import Any, Mapping


class WebhookVerificationError(Exception):
    pass


def _header(headers: Mapping[str, str], name: str) -> str:
    for key, value in headers.items():
        if key.lower() == name:
            return value
    return ""


def verify_webhook(raw_body: bytes | str, headers: Mapping[str, str], secret: str, *, tolerance_seconds: int = 300, now: float | None = None) -> dict[str, Any]:
    """Check Post-Yaps-Signature (``v1=`` + hex HMAC-SHA256 of ``<timestamp>.<raw body>``,
    keyed with the whole whsec_ secret) and the timestamp, then return the parsed event
    (``type``, ``createdAt``, ``data``). Pass the raw body exactly as received.
    Deduplicate on the Post-Yaps-Delivery header: delivery is at least once."""
    body = raw_body.encode() if isinstance(raw_body, str) else raw_body
    timestamp = _header(headers, "post-yaps-timestamp")
    signature = _header(headers, "post-yaps-signature")
    if not timestamp.isdigit():
        raise WebhookVerificationError("Missing or invalid Post-Yaps-Timestamp header.")
    if abs((time.time() if now is None else now) - int(timestamp)) > tolerance_seconds:
        raise WebhookVerificationError("The webhook timestamp is outside the allowed tolerance.")
    expected = "v1=" + hmac.new(secret.encode(), timestamp.encode() + b"." + body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature.encode(), expected.encode()):
        raise WebhookVerificationError("The webhook signature does not match.")
    return json.loads(body)
