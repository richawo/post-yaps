from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/media/ai-usage",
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

) -> Response[Any | Error]:
    """ Read brand and shared owner daily AI image successful-use and attempt allowances

     Returns current counters, limits, midnight UTC reset, supported aspects and whether image AI is
    enabled. Uses the existing saved payer and billing projection; missing or stale enforced billing
    requires an explicit Settings refresh. Does not generate, reserve quota, initialize billing or
    contact Stripe. Counters are admissions, not provider charge telemetry. Requires the media:read
    permission (Read the media library and download files).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | None:
    """ Read brand and shared owner daily AI image successful-use and attempt allowances

     Returns current counters, limits, midnight UTC reset, supported aspects and whether image AI is
    enabled. Uses the existing saved payer and billing projection; missing or stale enforced billing
    requires an explicit Settings refresh. Does not generate, reserve quota, initialize billing or
    contact Stripe. Counters are admissions, not provider charge telemetry. Requires the media:read
    permission (Read the media library and download files).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[Any | Error]:
    """ Read brand and shared owner daily AI image successful-use and attempt allowances

     Returns current counters, limits, midnight UTC reset, supported aspects and whether image AI is
    enabled. Uses the existing saved payer and billing projection; missing or stale enforced billing
    requires an explicit Settings refresh. Does not generate, reserve quota, initialize billing or
    contact Stripe. Counters are admissions, not provider charge telemetry. Requires the media:read
    permission (Read the media library and download files).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | None:
    """ Read brand and shared owner daily AI image successful-use and attempt allowances

     Returns current counters, limits, midnight UTC reset, supported aspects and whether image AI is
    enabled. Uses the existing saved payer and billing projection; missing or stale enforced billing
    requires an explicit Settings refresh. Does not generate, reserve quota, initialize billing or
    contact Stripe. Counters are admissions, not provider charge telemetry. Requires the media:read
    permission (Read the media library and download files).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
