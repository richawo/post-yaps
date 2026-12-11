from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_reviews_filter import GetReviewsFilter
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    filter_: GetReviewsFilter | Unset = UNSET,
    post_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_filter_: str | Unset = UNSET
    if not isinstance(filter_, Unset):
        json_filter_ = filter_.value

    params["filter"] = json_filter_

    json_post_id: str | Unset = UNSET
    if not isinstance(post_id, Unset):
        json_post_id = str(post_id)
    params["postId"] = json_post_id

    params["limit"] = limit

    params["cursor"] = cursor


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/reviews",
        "params": params,
    }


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
    filter_: GetReviewsFilter | Unset = UNSET,
    post_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Read workspace revision reviews and owner decisions

     Returns required, pendingCount, nextCursor and revision-specific saved snapshots/notes. pending
    includes only current draft requests; history may be superseded and does not approve a newer
    revision. Read-only with no billing initialization. Human decisions remain in the Post Yaps app; the
    API exposes no approval/rejection operation. Requires the posts:read permission (Read drafts,
    deliveries and preflight checks).

    Args:
        filter_ (GetReviewsFilter | Unset):
        post_id (UUID | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        filter_=filter_,
post_id=post_id,
limit=limit,
cursor=cursor,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    filter_: GetReviewsFilter | Unset = UNSET,
    post_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,

) -> Any | Error | None:
    """ Read workspace revision reviews and owner decisions

     Returns required, pendingCount, nextCursor and revision-specific saved snapshots/notes. pending
    includes only current draft requests; history may be superseded and does not approve a newer
    revision. Read-only with no billing initialization. Human decisions remain in the Post Yaps app; the
    API exposes no approval/rejection operation. Requires the posts:read permission (Read drafts,
    deliveries and preflight checks).

    Args:
        filter_ (GetReviewsFilter | Unset):
        post_id (UUID | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,
filter_=filter_,
post_id=post_id,
limit=limit,
cursor=cursor,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    filter_: GetReviewsFilter | Unset = UNSET,
    post_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Read workspace revision reviews and owner decisions

     Returns required, pendingCount, nextCursor and revision-specific saved snapshots/notes. pending
    includes only current draft requests; history may be superseded and does not approve a newer
    revision. Read-only with no billing initialization. Human decisions remain in the Post Yaps app; the
    API exposes no approval/rejection operation. Requires the posts:read permission (Read drafts,
    deliveries and preflight checks).

    Args:
        filter_ (GetReviewsFilter | Unset):
        post_id (UUID | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        filter_=filter_,
post_id=post_id,
limit=limit,
cursor=cursor,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    filter_: GetReviewsFilter | Unset = UNSET,
    post_id: UUID | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,

) -> Any | Error | None:
    """ Read workspace revision reviews and owner decisions

     Returns required, pendingCount, nextCursor and revision-specific saved snapshots/notes. pending
    includes only current draft requests; history may be superseded and does not approve a newer
    revision. Read-only with no billing initialization. Human decisions remain in the Post Yaps app; the
    API exposes no approval/rejection operation. Requires the posts:read permission (Read drafts,
    deliveries and preflight checks).

    Args:
        filter_ (GetReviewsFilter | Unset):
        post_id (UUID | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,
filter_=filter_,
post_id=post_id,
limit=limit,
cursor=cursor,

    )).parsed
