from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_posts_id_restore_body import PostPostsIdRestoreBody
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: PostPostsIdRestoreBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/posts/{id}/restore".format(id=quote(str(id), safe=""),),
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
    body: PostPostsIdRestoreBody,

) -> Response[Any | Error]:
    """ Restore one archived post as an undated draft at its exact revision

     Retains the same ID, content and article/media references, clears scheduledAt, and increments
    revision to invalidate old approval. Does not recover trashed media, create or change deliveries,
    repin backlog references or enable feed/planning policies. Refuses scheduled/non-archived posts.
    Requires an active Post Yaps trial or subscription in the current trial flow. UUIDs accept either
    hex case and return lowercase. After an uncertain result or conflict, read the post and compare
    state/revision; do not silently retry with a newer revision. Requires the posts:write permission
    (Create and edit drafts).

    Args:
        id (UUID):
        body (PostPostsIdRestoreBody):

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
    body: PostPostsIdRestoreBody,

) -> Any | Error | None:
    """ Restore one archived post as an undated draft at its exact revision

     Retains the same ID, content and article/media references, clears scheduledAt, and increments
    revision to invalidate old approval. Does not recover trashed media, create or change deliveries,
    repin backlog references or enable feed/planning policies. Refuses scheduled/non-archived posts.
    Requires an active Post Yaps trial or subscription in the current trial flow. UUIDs accept either
    hex case and return lowercase. After an uncertain result or conflict, read the post and compare
    state/revision; do not silently retry with a newer revision. Requires the posts:write permission
    (Create and edit drafts).

    Args:
        id (UUID):
        body (PostPostsIdRestoreBody):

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
    body: PostPostsIdRestoreBody,

) -> Response[Any | Error]:
    """ Restore one archived post as an undated draft at its exact revision

     Retains the same ID, content and article/media references, clears scheduledAt, and increments
    revision to invalidate old approval. Does not recover trashed media, create or change deliveries,
    repin backlog references or enable feed/planning policies. Refuses scheduled/non-archived posts.
    Requires an active Post Yaps trial or subscription in the current trial flow. UUIDs accept either
    hex case and return lowercase. After an uncertain result or conflict, read the post and compare
    state/revision; do not silently retry with a newer revision. Requires the posts:write permission
    (Create and edit drafts).

    Args:
        id (UUID):
        body (PostPostsIdRestoreBody):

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
    body: PostPostsIdRestoreBody,

) -> Any | Error | None:
    """ Restore one archived post as an undated draft at its exact revision

     Retains the same ID, content and article/media references, clears scheduledAt, and increments
    revision to invalidate old approval. Does not recover trashed media, create or change deliveries,
    repin backlog references or enable feed/planning policies. Refuses scheduled/non-archived posts.
    Requires an active Post Yaps trial or subscription in the current trial flow. UUIDs accept either
    hex case and return lowercase. After an uncertain result or conflict, read the post and compare
    state/revision; do not silently retry with a newer revision. Requires the posts:write permission
    (Create and edit drafts).

    Args:
        id (UUID):
        body (PostPostsIdRestoreBody):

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
