from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delivery import Delivery
from ...models.error import Error
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/deliveries/{id}".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Delivery | Error | None:
    if response.status_code == 200:
        response_200 = Delivery.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Delivery | Error]:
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

) -> Response[Delivery | Error]:
    """ Read one exact delivery state, time and retained outcome

     Workspace-scoped observation without platform calls, billing setup or business writes. Returns the
    same safe delivery fields as /posts delivery lists, including scheduledAt in epoch milliseconds and
    submission/update times. UUIDs accept either hex case and return lowercase. Expired or disconnected
    YouTube API receipts remain withheld; no checkpoint, frozen snapshot or credential is returned.
    Inbox is a handoff, not publication. After an uncertain reschedule, compare the observed time with
    the original requested and expected times before proposing another action. A read grants no mutation
    permission and must not silently replace the expected time. Requires the posts:read permission (Read
    drafts, deliveries and preflight checks).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Delivery | Error]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Delivery | Error | None:
    """ Read one exact delivery state, time and retained outcome

     Workspace-scoped observation without platform calls, billing setup or business writes. Returns the
    same safe delivery fields as /posts delivery lists, including scheduledAt in epoch milliseconds and
    submission/update times. UUIDs accept either hex case and return lowercase. Expired or disconnected
    YouTube API receipts remain withheld; no checkpoint, frozen snapshot or credential is returned.
    Inbox is a handoff, not publication. After an uncertain reschedule, compare the observed time with
    the original requested and expected times before proposing another action. A read grants no mutation
    permission and must not silently replace the expected time. Requires the posts:read permission (Read
    drafts, deliveries and preflight checks).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Delivery | Error
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Delivery | Error]:
    """ Read one exact delivery state, time and retained outcome

     Workspace-scoped observation without platform calls, billing setup or business writes. Returns the
    same safe delivery fields as /posts delivery lists, including scheduledAt in epoch milliseconds and
    submission/update times. UUIDs accept either hex case and return lowercase. Expired or disconnected
    YouTube API receipts remain withheld; no checkpoint, frozen snapshot or credential is returned.
    Inbox is a handoff, not publication. After an uncertain reschedule, compare the observed time with
    the original requested and expected times before proposing another action. A read grants no mutation
    permission and must not silently replace the expected time. Requires the posts:read permission (Read
    drafts, deliveries and preflight checks).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Delivery | Error]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Delivery | Error | None:
    """ Read one exact delivery state, time and retained outcome

     Workspace-scoped observation without platform calls, billing setup or business writes. Returns the
    same safe delivery fields as /posts delivery lists, including scheduledAt in epoch milliseconds and
    submission/update times. UUIDs accept either hex case and return lowercase. Expired or disconnected
    YouTube API receipts remain withheld; no checkpoint, frozen snapshot or credential is returned.
    Inbox is a handoff, not publication. After an uncertain reschedule, compare the observed time with
    the original requested and expected times before proposing another action. A read grants no mutation
    permission and must not silently replace the expected time. Requires the posts:read permission (Read
    drafts, deliveries and preflight checks).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Delivery | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
