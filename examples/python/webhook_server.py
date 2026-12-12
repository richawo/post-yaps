"""Receive Post Yaps webhooks in Python: know when a social post is published or fails.

A small HTTP server (standard library only) that checks each webhook's signature, then logs
the live post URL for delivery.published and the reason for delivery.failed. Create the
webhook in Post Yaps (Settings, Automation access, Webhooks, or POST /webhooks) and copy its
whsec_ secret.

    POST_YAPS_WEBHOOK_SECRET=whsec_... python webhook_server.py

Webhook events and retries: https://post.yaps.ai/docs/webhooks/
"""

import os
from http.server import BaseHTTPRequestHandler, HTTPServer

from post_yaps import WebhookVerificationError, verify_webhook

SECRET = os.environ.get("POST_YAPS_WEBHOOK_SECRET")
if not SECRET:
    raise SystemExit("Set POST_YAPS_WEBHOOK_SECRET to the webhook's whsec_ secret.")
seen: set[str] = set()  # use a database in production: delivery is at least once


class Handler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            # Verify the raw body exactly as received, before parsing it.
            event = verify_webhook(body, dict(self.headers), SECRET)
        except WebhookVerificationError:
            self.send_response(401)
            self.end_headers()
            return
        delivery_id = self.headers.get("Post-Yaps-Delivery")
        if delivery_id not in seen:
            if delivery_id:
                seen.add(delivery_id)
            data = event["data"]
            if event["type"] == "delivery.published":
                print(f"Published on {data['provider']}: {data['remoteUrl']}", flush=True)
            elif event["type"] == "delivery.failed":
                print(f"Failed on {data['provider']}: {data['message']}", flush=True)
            else:
                print(f"Received {event['type']}", flush=True)
        self.send_response(204)
        self.end_headers()


port = int(os.environ.get("PORT", "3000"))
print(f"Listening for Post Yaps webhooks on http://localhost:{port}", flush=True)
HTTPServer(("", port), Handler).serve_forever()
