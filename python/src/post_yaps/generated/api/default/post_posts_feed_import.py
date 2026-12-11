from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_posts_feed_import_body import PostPostsFeedImportBody
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: PostPostsFeedImportBody,
    idempotency_key: UUID,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/posts/feed-import",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PostPostsFeedImportBody,
    idempotency_key: UUID,

) -> Response[Any | Error]:
    """ Import selected articles and optionally append new drafts to the saved backlog

     Accepts 1 to 50 original identities, plain titles and exact HTTPS article links, plus timezone.
    Complete Post Yaps trial or subscription setup first. Draft admission does not establish publishing
    eligibility. Fetches no feed, article or media and supplies no targets or publication schedule.
    Exact links, including query/fragment, are remembered within this workspace. Optionally supply both
    queue.revision and rhythm.id/revision to atomically append newly created drafts after the existing
    backlog order. Queue revision 0 is only for an absent backlog. An existing queue must retain its
    pinned active rhythm. Stale queue, rhythm or draft references, source conflicts, unresolved
    automatic proposals or more than 20 total backlog drafts reject the whole selection. Prior edited,
    dated, scheduled, archived or missing articles are reported without replacement, resurrection or
    enrollment. Same-key replay preserves the original import and enrollment receipt and returns current
    draft states, even after the backlog drains; it does not append again or return a current queue
    snapshot. Existing owner-enabled automatic planning may date enrolled drafts at least 24 hours
    ahead. This import does not enable that policy, schedule delivery or publish. Imports predating
    article history are not automatically matched. Review content before approval and
    scheduling.Requires the posts:write permission (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PostPostsFeedImportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: PostPostsFeedImportBody,
    idempotency_key: UUID,

) -> Any | Error | None:
    """ Import selected articles and optionally append new drafts to the saved backlog

     Accepts 1 to 50 original identities, plain titles and exact HTTPS article links, plus timezone.
    Complete Post Yaps trial or subscription setup first. Draft admission does not establish publishing
    eligibility. Fetches no feed, article or media and supplies no targets or publication schedule.
    Exact links, including query/fragment, are remembered within this workspace. Optionally supply both
    queue.revision and rhythm.id/revision to atomically append newly created drafts after the existing
    backlog order. Queue revision 0 is only for an absent backlog. An existing queue must retain its
    pinned active rhythm. Stale queue, rhythm or draft references, source conflicts, unresolved
    automatic proposals or more than 20 total backlog drafts reject the whole selection. Prior edited,
    dated, scheduled, archived or missing articles are reported without replacement, resurrection or
    enrollment. Same-key replay preserves the original import and enrollment receipt and returns current
    draft states, even after the backlog drains; it does not append again or return a current queue
    snapshot. Existing owner-enabled automatic planning may date enrolled drafts at least 24 hours
    ahead. This import does not enable that policy, schedule delivery or publish. Imports predating
    article history are not automatically matched. Review content before approval and
    scheduling.Requires the posts:write permission (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PostPostsFeedImportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PostPostsFeedImportBody,
    idempotency_key: UUID,

) -> Response[Any | Error]:
    """ Import selected articles and optionally append new drafts to the saved backlog

     Accepts 1 to 50 original identities, plain titles and exact HTTPS article links, plus timezone.
    Complete Post Yaps trial or subscription setup first. Draft admission does not establish publishing
    eligibility. Fetches no feed, article or media and supplies no targets or publication schedule.
    Exact links, including query/fragment, are remembered within this workspace. Optionally supply both
    queue.revision and rhythm.id/revision to atomically append newly created drafts after the existing
    backlog order. Queue revision 0 is only for an absent backlog. An existing queue must retain its
    pinned active rhythm. Stale queue, rhythm or draft references, source conflicts, unresolved
    automatic proposals or more than 20 total backlog drafts reject the whole selection. Prior edited,
    dated, scheduled, archived or missing articles are reported without replacement, resurrection or
    enrollment. Same-key replay preserves the original import and enrollment receipt and returns current
    draft states, even after the backlog drains; it does not append again or return a current queue
    snapshot. Existing owner-enabled automatic planning may date enrolled drafts at least 24 hours
    ahead. This import does not enable that policy, schedule delivery or publish. Imports predating
    article history are not automatically matched. Review content before approval and
    scheduling.Requires the posts:write permission (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PostPostsFeedImportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PostPostsFeedImportBody,
    idempotency_key: UUID,

) -> Any | Error | None:
    """ Import selected articles and optionally append new drafts to the saved backlog

     Accepts 1 to 50 original identities, plain titles and exact HTTPS article links, plus timezone.
    Complete Post Yaps trial or subscription setup first. Draft admission does not establish publishing
    eligibility. Fetches no feed, article or media and supplies no targets or publication schedule.
    Exact links, including query/fragment, are remembered within this workspace. Optionally supply both
    queue.revision and rhythm.id/revision to atomically append newly created drafts after the existing
    backlog order. Queue revision 0 is only for an absent backlog. An existing queue must retain its
    pinned active rhythm. Stale queue, rhythm or draft references, source conflicts, unresolved
    automatic proposals or more than 20 total backlog drafts reject the whole selection. Prior edited,
    dated, scheduled, archived or missing articles are reported without replacement, resurrection or
    enrollment. Same-key replay preserves the original import and enrollment receipt and returns current
    draft states, even after the backlog drains; it does not append again or return a current queue
    snapshot. Existing owner-enabled automatic planning may date enrolled drafts at least 24 hours
    ahead. This import does not enable that policy, schedule delivery or publish. Imports predating
    article history are not automatically matched. Review content before approval and
    scheduling.Requires the posts:write permission (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PostPostsFeedImportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
