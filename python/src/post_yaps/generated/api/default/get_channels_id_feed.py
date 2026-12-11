from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.account_feed import AccountFeed
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/channels/{id}/feed".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AccountFeed | Error | None:
    if response.status_code == 200:
        response_200 = AccountFeed.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AccountFeed | Error]:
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
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,

) -> Response[AccountFeed | Error]:
    """ Posts published to one account through Post Yaps, newest first, with their latest metrics

     Also requires posts:read. Returns account, posts (deliveryId, postId, title, caption, mediaIds,
    scheduledAt, publishedAt, remoteId, remoteUrl, metrics) and nextCursor. Posts made outside Post Yaps
    are not listed. metrics is null when the platform does not share counts or none were collected yet.
    Expired or disconnected YouTube receipts and counts are withheld. Makes no platform call. Requires
    the channels:read permission (Read connected channel names).

    Args:
        id (UUID):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountFeed | Error]
     """


    kwargs = _get_kwargs(
        id=id,
limit=limit,
cursor=cursor,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,

) -> AccountFeed | Error | None:
    """ Posts published to one account through Post Yaps, newest first, with their latest metrics

     Also requires posts:read. Returns account, posts (deliveryId, postId, title, caption, mediaIds,
    scheduledAt, publishedAt, remoteId, remoteUrl, metrics) and nextCursor. Posts made outside Post Yaps
    are not listed. metrics is null when the platform does not share counts or none were collected yet.
    Expired or disconnected YouTube receipts and counts are withheld. Makes no platform call. Requires
    the channels:read permission (Read connected channel names).

    Args:
        id (UUID):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountFeed | Error
     """


    return sync_detailed(
        id=id,
client=client,
limit=limit,
cursor=cursor,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,

) -> Response[AccountFeed | Error]:
    """ Posts published to one account through Post Yaps, newest first, with their latest metrics

     Also requires posts:read. Returns account, posts (deliveryId, postId, title, caption, mediaIds,
    scheduledAt, publishedAt, remoteId, remoteUrl, metrics) and nextCursor. Posts made outside Post Yaps
    are not listed. metrics is null when the platform does not share counts or none were collected yet.
    Expired or disconnected YouTube receipts and counts are withheld. Makes no platform call. Requires
    the channels:read permission (Read connected channel names).

    Args:
        id (UUID):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountFeed | Error]
     """


    kwargs = _get_kwargs(
        id=id,
limit=limit,
cursor=cursor,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,

) -> AccountFeed | Error | None:
    """ Posts published to one account through Post Yaps, newest first, with their latest metrics

     Also requires posts:read. Returns account, posts (deliveryId, postId, title, caption, mediaIds,
    scheduledAt, publishedAt, remoteId, remoteUrl, metrics) and nextCursor. Posts made outside Post Yaps
    are not listed. metrics is null when the platform does not share counts or none were collected yet.
    Expired or disconnected YouTube receipts and counts are withheld. Makes no platform call. Requires
    the channels:read permission (Read connected channel names).

    Args:
        id (UUID):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountFeed | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
limit=limit,
cursor=cursor,

    )).parsed
