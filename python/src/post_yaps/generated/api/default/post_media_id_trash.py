from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_media_id_trash_body import PostMediaIdTrashBody
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: PostMediaIdTrashBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/media/{id}/trash".format(id=quote(str(id), safe=""),),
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
    body: PostMediaIdTrashBody,

) -> Response[Any | Error]:
    """ Move one unused ready file to seven-day recoverable trash

     Send only {}. UUIDs accept either hex case and normalize lowercase. Refuses references from active
    content, deliveries or Studio work. Returns ok,id,trashedAt,purgeAfter after guarded confirmation.
    Does not immediately delete R2 objects or release reserved capacity. No automatic retry or inverse
    restore after uncertain responses/conflicts; read this exact id in library and trash before asking
    for another decision. Preserves existing retention, authority and deletion fences, with no billing
    initialization. Requires the media:write permission (Upload media).

    Args:
        id (UUID):
        body (PostMediaIdTrashBody):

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
    body: PostMediaIdTrashBody,

) -> Any | Error | None:
    """ Move one unused ready file to seven-day recoverable trash

     Send only {}. UUIDs accept either hex case and normalize lowercase. Refuses references from active
    content, deliveries or Studio work. Returns ok,id,trashedAt,purgeAfter after guarded confirmation.
    Does not immediately delete R2 objects or release reserved capacity. No automatic retry or inverse
    restore after uncertain responses/conflicts; read this exact id in library and trash before asking
    for another decision. Preserves existing retention, authority and deletion fences, with no billing
    initialization. Requires the media:write permission (Upload media).

    Args:
        id (UUID):
        body (PostMediaIdTrashBody):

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
    body: PostMediaIdTrashBody,

) -> Response[Any | Error]:
    """ Move one unused ready file to seven-day recoverable trash

     Send only {}. UUIDs accept either hex case and normalize lowercase. Refuses references from active
    content, deliveries or Studio work. Returns ok,id,trashedAt,purgeAfter after guarded confirmation.
    Does not immediately delete R2 objects or release reserved capacity. No automatic retry or inverse
    restore after uncertain responses/conflicts; read this exact id in library and trash before asking
    for another decision. Preserves existing retention, authority and deletion fences, with no billing
    initialization. Requires the media:write permission (Upload media).

    Args:
        id (UUID):
        body (PostMediaIdTrashBody):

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
    body: PostMediaIdTrashBody,

) -> Any | Error | None:
    """ Move one unused ready file to seven-day recoverable trash

     Send only {}. UUIDs accept either hex case and normalize lowercase. Refuses references from active
    content, deliveries or Studio work. Returns ok,id,trashedAt,purgeAfter after guarded confirmation.
    Does not immediately delete R2 objects or release reserved capacity. No automatic retry or inverse
    restore after uncertain responses/conflicts; read this exact id in library and trash before asking
    for another decision. Preserves existing retention, authority and deletion fences, with no billing
    initialization. Requires the media:write permission (Upload media).

    Args:
        id (UUID):
        body (PostMediaIdTrashBody):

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
