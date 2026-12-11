from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import File, FileTypes
from io import BytesIO
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    number: int,
    *,
    body: File,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/media/{id}/parts/{number}".format(id=quote(str(id), safe=""),number=quote(str(number), safe=""),),
    }

    _kwargs["content"] = body.payload
    headers["Content-Type"] = "application/octet-stream"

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
    number: int,
    *,
    client: AuthenticatedClient | Client,
    body: File,

) -> Response[Any | Error]:
    """ Upload one binary part using the returned chunkSize

     The body is the raw bytes of this part: exactly chunkSize bytes, except the last part, which holds
    the remainder. Requires the media:write permission (Upload media).

    Args:
        id (UUID):
        number (int):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
number=number,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    number: int,
    *,
    client: AuthenticatedClient | Client,
    body: File,

) -> Any | Error | None:
    """ Upload one binary part using the returned chunkSize

     The body is the raw bytes of this part: exactly chunkSize bytes, except the last part, which holds
    the remainder. Requires the media:write permission (Upload media).

    Args:
        id (UUID):
        number (int):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        id=id,
number=number,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    number: int,
    *,
    client: AuthenticatedClient | Client,
    body: File,

) -> Response[Any | Error]:
    """ Upload one binary part using the returned chunkSize

     The body is the raw bytes of this part: exactly chunkSize bytes, except the last part, which holds
    the remainder. Requires the media:write permission (Upload media).

    Args:
        id (UUID):
        number (int):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
number=number,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    number: int,
    *,
    client: AuthenticatedClient | Client,
    body: File,

) -> Any | Error | None:
    """ Upload one binary part using the returned chunkSize

     The body is the raw bytes of this part: exactly chunkSize bytes, except the last part, which holds
    the remainder. Requires the media:write permission (Upload media).

    Args:
        id (UUID):
        number (int):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        id=id,
number=number,
client=client,
body=body,

    )).parsed
