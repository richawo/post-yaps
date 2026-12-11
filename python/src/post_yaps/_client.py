"""The PostYaps client: plain dicts in, typed models out, with safe retries."""

from __future__ import annotations

import json
import os
import random
import time
import uuid
from types import ModuleType
from typing import Any, Mapping

import httpx

from .generated.api.default import (
    delete_webhooks_id,
    get_allowance_forecast,
    get_onboarding_brand,
    get_setup,
    get_setup_connect,
    post_allowance_forecast,
    post_posts_id_queue,
    put_onboarding,
    get_captions_usage,
    get_channels,
    get_channels_id_feed,
    get_channels_id_pinterest_boards,
    get_channels_id_settings,
    get_deliveries_id,
    get_insights,
    get_insights_history,
    get_media,
    get_media_ai_usage,
    get_posting_queue,
    get_posts,
    get_posts_id,
    get_posts_id_analytics,
    get_posts_id_preflight,
    get_progress,
    get_reviews,
    get_rhythms,
    get_rhythms_id_preview,
    get_stock,
    get_webhooks,
    get_webhooks_id_deliveries,
    get_workspace,
    post_captions_assist,
    post_deliveries_id_cancel,
    post_deliveries_id_reschedule,
    post_media,
    post_media_from_url,
    post_media_generate,
    post_media_id_complete,
    post_media_id_restore,
    post_media_id_trash,
    post_posts,
    post_posts_feed_import,
    post_posts_id_archive,
    post_posts_id_restore,
    post_posts_id_review,
    post_posts_id_schedule,
    post_posts_import,
    post_posts_plan,
    post_posts_quick,
    post_posts_quick_batch,
    post_posts_schedule_batch,
    post_rhythms_id_archive,
    post_webhooks,
    post_webhooks_id_test,
    put_media_id_parts_number,
    put_posting_queue,
    put_posts_id,
    put_rhythms_id,
)
from .generated.client import AuthenticatedClient
from .generated.models import (
    AccountFeed,
    ChannelList,
    CreatedWebhook,
    Delivery,
    ImportedMedia,
    MediaList,
    Post,
    PostAnalytics,
    QuickPostResult,
    ScheduleResult,
    WebhookList,
    Workspace,
)

DEFAULT_BASE_URL = "https://post.yaps.ai/api/v1"
Body = Mapping[str, Any]


class PostYapsError(Exception):
    """A non-2xx response. ``message`` says what went wrong and what to do next."""

    def __init__(self, status: int, body: Any, retry_after: float | None, idempotency_key: str | None) -> None:
        error = body if isinstance(body, dict) and isinstance(body.get("error"), str) else None
        self.message: str = error["error"] if error else f"Post Yaps returned HTTP {status}."
        super().__init__(self.message)
        self.status = status
        self.body = body
        self.issues: list[dict[str, str]] | None = error.get("issues") if error else None
        self.retry_after = retry_after
        #: The key this request was sent with. Reuse it to retry the same request safely.
        self.idempotency_key = idempotency_key


def _retry_after(response: httpx.Response) -> float | None:
    try:
        value = float(response.headers.get("retry-after", ""))
    except ValueError:
        return None
    return value if value >= 0 else None


class _RetryTransport(httpx.BaseTransport):
    """Retries only requests that are safe to repeat: reads, and writes that carry an
    Idempotency-Key (the server replays the original result). Calls that spend quota,
    such as caption suggestions or AI images, are never retried automatically."""

    def __init__(self, inner: httpx.BaseTransport, max_retries: int, max_retry_delay: float) -> None:
        self._inner, self._max_retries, self._max_delay = inner, max_retries, max_retry_delay

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        safe = request.method in ("GET", "HEAD") or "idempotency-key" in request.headers
        attempt = 0
        while True:
            backoff = min(8.0, 0.5 * 2**attempt) * (0.5 + random.random() / 2)
            try:
                response = self._inner.handle_request(request)
            except httpx.TransportError:
                if not safe or attempt >= self._max_retries:
                    raise
                time.sleep(backoff)
                attempt += 1
                continue
            retryable = response.status_code == 429 or (response.status_code >= 500 and response.status_code != 501)
            if not safe or not retryable or attempt >= self._max_retries:
                return response
            wait = _retry_after(response)
            wait = backoff if wait is None else wait
            if wait > self._max_delay:
                return response
            response.close()
            time.sleep(wait)
            attempt += 1

    def close(self) -> None:
        self._inner.close()


class PostYaps:
    """The Post Yaps API. Create a key in Post Yaps under Settings → Automation access.

    Calls that create or schedule send a fresh Idempotency-Key unless you pass
    ``idempotency_key``. Retries reuse it, so a lost response never creates a duplicate.
    """

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        max_retries: int = 2,
        max_retry_delay: float = 60.0,
        timeout: float = 30.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        key = api_key or os.environ.get("POST_YAPS_API_KEY")
        if not key:
            raise ValueError("Pass api_key or set POST_YAPS_API_KEY. Create a key in Post Yaps under Settings → Automation access.")
        #: The generated client, for calling an operation in ``post_yaps.generated`` directly (including asyncio variants).
        self.raw = AuthenticatedClient(base_url=base_url, token=key, timeout=httpx.Timeout(timeout))
        self._http = httpx.Client(
            base_url=base_url,
            headers={"Authorization": f"Bearer {key}"},
            timeout=timeout,
            transport=_RetryTransport(transport or httpx.HTTPTransport(), max_retries, max_retry_delay),
        )
        self.raw.set_httpx_client(self._http)
        self.workspace = _Workspace(self)
        self.setup = _Setup(self)
        self.allowance = _Allowance(self)
        self.channels = _Channels(self)
        self.posts = _Posts(self)
        self.reviews = _Reviews(self)
        self.deliveries = _Deliveries(self)
        self.rhythms = _Rhythms(self)
        self.posting_queue = _PostingQueue(self)
        self.media = _Media(self)
        self.stock = _Stock(self)
        self.captions = _Captions(self)
        self.insights = _Insights(self)
        self.progress = _Progress(self)
        self.webhooks = _Webhooks(self)

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> PostYaps:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def _request(
        self,
        method: str,
        path: str,
        operation: ModuleType,
        *,
        json_body: Body | None = None,
        params: Mapping[str, Any] | None = None,
        content: bytes | None = None,
        keyed: bool = False,
        idempotency_key: str | None = None,
    ) -> Any:
        headers: dict[str, str] = {}
        key = (idempotency_key or str(uuid.uuid4())) if keyed else None
        if key:
            headers["Idempotency-Key"] = key
        if content is not None:
            headers["Content-Type"] = "application/octet-stream"
        query = {name: ",".join(value) if isinstance(value, (list, tuple)) else value for name, value in (params or {}).items() if value is not None}
        response = self._http.request(method, path, json=json_body, params=query, content=content, headers=headers)
        if response.status_code >= 400:
            try:
                body: Any = response.json()
            except ValueError:
                body = response.text
            raise PostYapsError(response.status_code, body, _retry_after(response), key)
        parsed = operation._parse_response(client=self.raw, response=response)
        if parsed is not None:
            return parsed
        return json.loads(response.content) if response.content else None


class _Resource:
    def __init__(self, client: PostYaps) -> None:
        self._client = client


class _Workspace(_Resource):
    def get(self) -> Workspace:
        """Orientation: accounts with their platform rules, key permissions, policy and limits. Start here."""
        return self._client._request("GET", "/workspace", get_workspace)


class _Setup(_Resource):
    def get(self) -> Any:
        """Setup steps, the next step and who must do it, plan state and connected accounts."""
        return self._client._request("GET", "/setup", get_setup)

    def connect_link(self, platforms: list[str], *, handle: str | None = None) -> Any:
        """One link that takes the workspace owner through connecting up to 8 networks."""
        return self._client._request("GET", "/setup/connect", get_setup_connect, params={"platforms": platforms, "handle": handle})

    def save_answers(self, answers: Body, *, complete: bool | None = None) -> Any:
        """Save what the user said about how they want to use Post Yaps. Never publishes."""
        body: dict[str, Any] = {"answers": answers, **({"complete": complete} if complete is not None else {})}
        return self._client._request("PUT", "/onboarding", put_onboarding, json_body=body)

    def brand(self, url: str) -> Any:
        """Read a public website for brand name, description, colours, logo and linked accounts. Saves nothing."""
        return self._client._request("GET", "/onboarding/brand", get_onboarding_brand, params={"url": url})


class _Allowance(_Resource):
    def forecast(self, body: Body | None = None) -> Any:
        """This month's posts. Pass postIds, channelIds or targets to see what scheduling would add."""
        if body is None:
            return self._client._request("GET", "/allowance/forecast", get_allowance_forecast)
        return self._client._request("POST", "/allowance/forecast", post_allowance_forecast, json_body=body)


class _Channels(_Resource):
    def list(self) -> ChannelList:
        return self._client._request("GET", "/channels", get_channels)

    def settings(self, id: str) -> Any:
        return self._client._request("GET", f"/channels/{id}/settings", get_channels_id_settings)

    def pinterest_boards(self, id: str, *, bookmark: str | None = None) -> Any:
        return self._client._request("GET", f"/channels/{id}/pinterest-boards", get_channels_id_pinterest_boards, params={"bookmark": bookmark})

    def feed(self, id: str, *, limit: int | None = None, cursor: str | None = None) -> AccountFeed:
        """Posts Post Yaps published to this account, newest first, with their latest metrics."""
        return self._client._request("GET", f"/channels/{id}/feed", get_channels_id_feed, params={"limit": limit, "cursor": cursor})


class _Posts(_Resource):
    def list(self, **params: Any) -> Any:
        """Filters: kind, postState, q, limit, cursor, deliveryCursor, from, to, status, channels, planned."""
        return self._client._request("GET", "/posts", get_posts, params=params)

    def get(self, id: str) -> Post:
        return self._client._request("GET", f"/posts/{id}", get_posts_id)

    def quick(self, body: Body, *, idempotency_key: str | None = None) -> QuickPostResult:
        """Create a draft from a caption and channel ids. The result lists issues to resolve before scheduling."""
        return self._client._request("POST", "/posts/quick", post_posts_quick, json_body=body, keyed=True, idempotency_key=idempotency_key)

    def quick_batch(self, body: Body, *, idempotency_key: str | None = None) -> Any:
        return self._client._request("POST", "/posts/quick-batch", post_posts_quick_batch, json_body=body, keyed=True, idempotency_key=idempotency_key)

    def create(self, body: Body, *, idempotency_key: str | None = None) -> Any:
        """Create a draft from a full content document."""
        return self._client._request("POST", "/posts", post_posts, json_body=body, keyed=True, idempotency_key=idempotency_key)

    def update(self, id: str, body: Body) -> Any:
        """Replace a draft at its current revision."""
        return self._client._request("PUT", f"/posts/{id}", put_posts_id, json_body=body)

    def import_drafts(self, body: Body, *, idempotency_key: str | None = None) -> Any:
        return self._client._request("POST", "/posts/import", post_posts_import, json_body=body, keyed=True, idempotency_key=idempotency_key)

    def feed_import(self, body: Body, *, idempotency_key: str | None = None) -> Any:
        return self._client._request("POST", "/posts/feed-import", post_posts_feed_import, json_body=body, keyed=True, idempotency_key=idempotency_key)

    def plan(self, body: Body, *, idempotency_key: str | None = None) -> Any:
        """Save or clear planned times. Does not schedule."""
        return self._client._request("POST", "/posts/plan", post_posts_plan, json_body=body, keyed=True, idempotency_key=idempotency_key)

    def schedule(self, id: str, *, revision: int, idempotency_key: str | None = None) -> ScheduleResult:
        """Schedule one draft at its saved time. Publishes to real accounts: get the user's explicit approval first."""
        return self._client._request("POST", f"/posts/{id}/schedule", post_posts_id_schedule, json_body={"revision": revision}, keyed=True, idempotency_key=idempotency_key)

    def queue(self, id: str, *, revision: int, rhythm: str | None = None, idempotency_key: str | None = None) -> Any:
        """Schedule one draft at the next free rhythm slot. Publishes to real accounts: get the user's explicit approval first."""
        body: dict[str, Any] = {"revision": revision, **({"rhythm": rhythm} if rhythm else {})}
        return self._client._request("POST", f"/posts/{id}/queue", post_posts_id_queue, json_body=body, keyed=True, idempotency_key=idempotency_key)

    def schedule_batch(self, body: Body, *, idempotency_key: str | None = None) -> Any:
        return self._client._request("POST", "/posts/schedule-batch", post_posts_schedule_batch, json_body=body, keyed=True, idempotency_key=idempotency_key)

    def preflight(self, id: str) -> Any:
        return self._client._request("GET", f"/posts/{id}/preflight", get_posts_id_preflight)

    def analytics(self, id: str) -> PostAnalytics:
        return self._client._request("GET", f"/posts/{id}/analytics", get_posts_id_analytics)

    def archive(self, id: str, *, revision: int) -> Any:
        return self._client._request("POST", f"/posts/{id}/archive", post_posts_id_archive, json_body={"revision": revision})

    def restore(self, id: str, *, revision: int) -> Any:
        return self._client._request("POST", f"/posts/{id}/restore", post_posts_id_restore, json_body={"revision": revision})

    def request_review(self, id: str, *, revision: int) -> Any:
        """Ask a workspace owner to approve this exact revision in the Post Yaps app."""
        return self._client._request("POST", f"/posts/{id}/review", post_posts_id_review, json_body={"revision": revision})


class _Reviews(_Resource):
    def list(self, **params: Any) -> Any:
        return self._client._request("GET", "/reviews", get_reviews, params=params)


class _Deliveries(_Resource):
    def get(self, id: str) -> Delivery:
        return self._client._request("GET", f"/deliveries/{id}", get_deliveries_id)

    def cancel(self, id: str) -> Any:
        return self._client._request("POST", f"/deliveries/{id}/cancel", post_deliveries_id_cancel)

    def reschedule(self, id: str, body: Body) -> Any:
        return self._client._request("POST", f"/deliveries/{id}/reschedule", post_deliveries_id_reschedule, json_body=body)


class _Rhythms(_Resource):
    def list(self) -> Any:
        return self._client._request("GET", "/rhythms", get_rhythms)

    def save(self, id: str, body: Body) -> Any:
        return self._client._request("PUT", f"/rhythms/{id}", put_rhythms_id, json_body=body)

    def archive(self, id: str, body: Body) -> Any:
        return self._client._request("POST", f"/rhythms/{id}/archive", post_rhythms_id_archive, json_body=body)

    def preview(self, id: str, **params: Any) -> Any:
        """Parameters: revision, from, count and optionally excludePosts."""
        return self._client._request("GET", f"/rhythms/{id}/preview", get_rhythms_id_preview, params=params)


class _PostingQueue(_Resource):
    def get(self) -> Any:
        return self._client._request("GET", "/posting-queue", get_posting_queue)

    def save(self, body: Body, *, idempotency_key: str | None = None) -> Any:
        return self._client._request("PUT", "/posting-queue", put_posting_queue, json_body=body, keyed=True, idempotency_key=idempotency_key)


class _Media(_Resource):
    def list(self, **params: Any) -> MediaList:
        return self._client._request("GET", "/media", get_media, params=params)

    def from_url(self, url: str, *, name: str | None = None) -> ImportedMedia:
        """Import a JPEG, PNG or WebP image (up to 20 MB) from a public https URL."""
        return self._client._request("POST", "/media/from-url", post_media_from_url, json_body={"url": url, **({"name": name} if name else {})})

    def generate(self, body: Body) -> Any:
        return self._client._request("POST", "/media/generate", post_media_generate, json_body=body)

    def ai_usage(self) -> Any:
        return self._client._request("GET", "/media/ai-usage", get_media_ai_usage)

    def trash(self, id: str) -> Any:
        return self._client._request("POST", f"/media/{id}/trash", post_media_id_trash, json_body={})

    def restore(self, id: str) -> Any:
        return self._client._request("POST", f"/media/{id}/restore", post_media_id_restore, json_body={})

    def download(self, id: str) -> bytes:
        response = self._client._http.get(f"/media/{id}/file")
        if response.status_code >= 400:
            raise PostYapsError(response.status_code, response.json() if response.headers.get("content-type", "").startswith("application/json") else response.text, _retry_after(response), None)
        return response.content

    def upload(self, data: bytes, *, mime: str, width: int, height: int, duration: float | None = None, name: str | None = None) -> Any:
        """Upload a file in one call: starts a multipart upload, sends each part and completes it."""
        details = {"mime": mime, "bytes": len(data), "width": width, "height": height, **({"duration": duration} if duration is not None else {}), **({"name": name} if name else {})}
        started = self._client._request("POST", "/media", post_media, json_body=details)
        size = started["chunkSize"]
        for part, start in enumerate(range(0, len(data), size), start=1):
            self._client._request("PUT", f"/media/{started['id']}/parts/{part}", put_media_id_parts_number, content=data[start : start + size])
        return self._client._request("POST", f"/media/{started['id']}/complete", post_media_id_complete)


class _Stock(_Resource):
    def search(self, q: str, *, page: int | None = None) -> Any:
        return self._client._request("GET", "/stock", get_stock, params={"q": q, "page": page})


class _Captions(_Resource):
    def assist(self, body: Body) -> Any:
        """Draft or rewrite a caption. Consumes one daily suggestion and is never retried automatically."""
        return self._client._request("POST", "/captions/assist", post_captions_assist, json_body=body)

    def usage(self) -> Any:
        return self._client._request("GET", "/captions/usage", get_captions_usage)


class _Insights(_Resource):
    def get(self, **params: Any) -> Any:
        return self._client._request("GET", "/insights", get_insights, params=params)

    def history(self, delivery_id: str, *, limit: int | None = None, before: int | None = None) -> Any:
        return self._client._request("GET", "/insights/history", get_insights_history, params={"deliveryId": delivery_id, "limit": limit, "before": before})


class _Progress(_Resource):
    def get(self, *, timezone: str | None = None) -> Any:
        return self._client._request("GET", "/progress", get_progress, params={"timezone": timezone})


class _Webhooks(_Resource):
    def list(self) -> WebhookList:
        return self._client._request("GET", "/webhooks", get_webhooks)

    def create(self, url: str, *, events: list[str] | None = None, description: str | None = None) -> CreatedWebhook:
        """The returned ``secret`` is shown only once. Store it to verify deliveries with verify_webhook."""
        body: dict[str, Any] = {"url": url, **({"events": events} if events else {}), **({"description": description} if description else {})}
        return self._client._request("POST", "/webhooks", post_webhooks, json_body=body)

    def delete(self, id: str) -> Any:
        return self._client._request("DELETE", f"/webhooks/{id}", delete_webhooks_id)

    def test(self, id: str) -> Any:
        return self._client._request("POST", f"/webhooks/{id}/test", post_webhooks_id_test)

    def deliveries(self, id: str) -> Any:
        return self._client._request("GET", f"/webhooks/{id}/deliveries", get_webhooks_id_deliveries)
