from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_posts_id_review_body import PostPostsIdReviewBody
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: PostPostsIdReviewBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/posts/{id}/review".format(id=quote(str(id), safe=""),),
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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PostPostsIdReviewBody,

) -> Response[Any | Error]:
    """ Request human owner review of the exact current draft revision

     Creates the existing in-app request/notice and freezes the saved revision; never sends email, edits
    content, dates, schedules or publishes. Returns ok, postId, revision, current state and created.
    Repeating the same revision retains an existing request or human decision without resetting it.
    Requires the original current owner key and full permissions at mutation/readback. UUIDs accept
    either hex case and return lowercase. No Idempotency-Key: post ID and exact revision identify the
    request. After an uncertain reply or conflict, read /reviews?postId= and the current post before
    another request; never silently substitute a newer revision. Approval and rejection remain human-
    only in the native app. Requires the posts:write permission (Create and edit drafts).

    Args:
        id (UUID):
        body (PostPostsIdReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PostPostsIdReviewBody,

) -> Any | Error | None:
    """ Request human owner review of the exact current draft revision

     Creates the existing in-app request/notice and freezes the saved revision; never sends email, edits
    content, dates, schedules or publishes. Returns ok, postId, revision, current state and created.
    Repeating the same revision retains an existing request or human decision without resetting it.
    Requires the original current owner key and full permissions at mutation/readback. UUIDs accept
    either hex case and return lowercase. No Idempotency-Key: post ID and exact revision identify the
    request. After an uncertain reply or conflict, read /reviews?postId= and the current post before
    another request; never silently substitute a newer revision. Approval and rejection remain human-
    only in the native app. Requires the posts:write permission (Create and edit drafts).

    Args:
        id (UUID):
        body (PostPostsIdReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PostPostsIdReviewBody,

) -> Response[Any | Error]:
    """ Request human owner review of the exact current draft revision

     Creates the existing in-app request/notice and freezes the saved revision; never sends email, edits
    content, dates, schedules or publishes. Returns ok, postId, revision, current state and created.
    Repeating the same revision retains an existing request or human decision without resetting it.
    Requires the original current owner key and full permissions at mutation/readback. UUIDs accept
    either hex case and return lowercase. No Idempotency-Key: post ID and exact revision identify the
    request. After an uncertain reply or conflict, read /reviews?postId= and the current post before
    another request; never silently substitute a newer revision. Approval and rejection remain human-
    only in the native app. Requires the posts:write permission (Create and edit drafts).

    Args:
        id (UUID):
        body (PostPostsIdReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PostPostsIdReviewBody,

) -> Any | Error | None:
    """ Request human owner review of the exact current draft revision

     Creates the existing in-app request/notice and freezes the saved revision; never sends email, edits
    content, dates, schedules or publishes. Returns ok, postId, revision, current state and created.
    Repeating the same revision retains an existing request or human decision without resetting it.
    Requires the original current owner key and full permissions at mutation/readback. UUIDs accept
    either hex case and return lowercase. No Idempotency-Key: post ID and exact revision identify the
    request. After an uncertain reply or conflict, read /reviews?postId= and the current post before
    another request; never silently substitute a newer revision. Approval and rejection remain human-
    only in the native app. Requires the posts:write permission (Create and edit drafts).

    Args:
        id (UUID):
        body (PostPostsIdReviewBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
