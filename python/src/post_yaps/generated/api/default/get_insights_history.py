from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    delivery_id: str,
    limit: int | Unset = 100,
    before: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["deliveryId"] = delivery_id

    params["limit"] = limit

    params["before"] = before


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/insights/history",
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
    delivery_id: str,
    limit: int | Unset = 100,
    before: int | Unset = UNSET,

) -> Response[Any | Error]:
    """ Read timestamped cumulative observations for a published delivery

     Newest first, retained for 5 years (30 days for YouTube). Missing counters remain null. Imported
    latest baselines do not reconstruct earlier history. Corrections and removed engagement can lower
    later values. Requires the posts:read permission (Read drafts, deliveries and preflight checks).

    Args:
        delivery_id (str):
        limit (int | Unset):  Default: 100.
        before (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        delivery_id=delivery_id,
limit=limit,
before=before,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    delivery_id: str,
    limit: int | Unset = 100,
    before: int | Unset = UNSET,

) -> Any | Error | None:
    """ Read timestamped cumulative observations for a published delivery

     Newest first, retained for 5 years (30 days for YouTube). Missing counters remain null. Imported
    latest baselines do not reconstruct earlier history. Corrections and removed engagement can lower
    later values. Requires the posts:read permission (Read drafts, deliveries and preflight checks).

    Args:
        delivery_id (str):
        limit (int | Unset):  Default: 100.
        before (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,
delivery_id=delivery_id,
limit=limit,
before=before,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    delivery_id: str,
    limit: int | Unset = 100,
    before: int | Unset = UNSET,

) -> Response[Any | Error]:
    """ Read timestamped cumulative observations for a published delivery

     Newest first, retained for 5 years (30 days for YouTube). Missing counters remain null. Imported
    latest baselines do not reconstruct earlier history. Corrections and removed engagement can lower
    later values. Requires the posts:read permission (Read drafts, deliveries and preflight checks).

    Args:
        delivery_id (str):
        limit (int | Unset):  Default: 100.
        before (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        delivery_id=delivery_id,
limit=limit,
before=before,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    delivery_id: str,
    limit: int | Unset = 100,
    before: int | Unset = UNSET,

) -> Any | Error | None:
    """ Read timestamped cumulative observations for a published delivery

     Newest first, retained for 5 years (30 days for YouTube). Missing counters remain null. Imported
    latest baselines do not reconstruct earlier history. Corrections and removed engagement can lower
    later values. Requires the posts:read permission (Read drafts, deliveries and preflight checks).

    Args:
        delivery_id (str):
        limit (int | Unset):  Default: 100.
        before (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,
delivery_id=delivery_id,
limit=limit,
before=before,

    )).parsed
