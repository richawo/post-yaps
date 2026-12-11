from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_media_kind import GetMediaKind
from ...models.get_media_trash import GetMediaTrash
from ...models.media_list import MediaList
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    q: str | Unset = UNSET,
    kind: GetMediaKind | Unset = UNSET,
    trash: GetMediaTrash | Unset = UNSET,
    ids: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["q"] = q

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind.value

    params["kind"] = json_kind

    json_trash: str | Unset = UNSET
    if not isinstance(trash, Unset):
        json_trash = trash.value

    params["trash"] = json_trash

    params["ids"] = ids


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/media",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | MediaList | None:
    if response.status_code == 200:
        response_200 = MediaList.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | MediaList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    q: str | Unset = UNSET,
    kind: GetMediaKind | Unset = UNSET,
    trash: GetMediaTrash | Unset = UNSET,
    ids: str | Unset = UNSET,

) -> Response[Error | MediaList]:
    """ Read library or retained trash, with filters and exact IDs

     Reads current metadata and reserved-capacity accounting without billing initialization or contacting
    storage. Current state cannot attribute another request/person or prove physical cleanup. After
    uncertain trash/restore, read the exact id in active library and trash before an explicit new
    decision. Do not infer permission to invert an action. Requires the media:read permission (Read the
    media library and download files).

    Args:
        limit (int | Unset):
        cursor (str | Unset):
        q (str | Unset):
        kind (GetMediaKind | Unset):
        trash (GetMediaTrash | Unset):
        ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MediaList]
     """


    kwargs = _get_kwargs(
        limit=limit,
cursor=cursor,
q=q,
kind=kind,
trash=trash,
ids=ids,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    q: str | Unset = UNSET,
    kind: GetMediaKind | Unset = UNSET,
    trash: GetMediaTrash | Unset = UNSET,
    ids: str | Unset = UNSET,

) -> Error | MediaList | None:
    """ Read library or retained trash, with filters and exact IDs

     Reads current metadata and reserved-capacity accounting without billing initialization or contacting
    storage. Current state cannot attribute another request/person or prove physical cleanup. After
    uncertain trash/restore, read the exact id in active library and trash before an explicit new
    decision. Do not infer permission to invert an action. Requires the media:read permission (Read the
    media library and download files).

    Args:
        limit (int | Unset):
        cursor (str | Unset):
        q (str | Unset):
        kind (GetMediaKind | Unset):
        trash (GetMediaTrash | Unset):
        ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MediaList
     """


    return sync_detailed(
        client=client,
limit=limit,
cursor=cursor,
q=q,
kind=kind,
trash=trash,
ids=ids,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    q: str | Unset = UNSET,
    kind: GetMediaKind | Unset = UNSET,
    trash: GetMediaTrash | Unset = UNSET,
    ids: str | Unset = UNSET,

) -> Response[Error | MediaList]:
    """ Read library or retained trash, with filters and exact IDs

     Reads current metadata and reserved-capacity accounting without billing initialization or contacting
    storage. Current state cannot attribute another request/person or prove physical cleanup. After
    uncertain trash/restore, read the exact id in active library and trash before an explicit new
    decision. Do not infer permission to invert an action. Requires the media:read permission (Read the
    media library and download files).

    Args:
        limit (int | Unset):
        cursor (str | Unset):
        q (str | Unset):
        kind (GetMediaKind | Unset):
        trash (GetMediaTrash | Unset):
        ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MediaList]
     """


    kwargs = _get_kwargs(
        limit=limit,
cursor=cursor,
q=q,
kind=kind,
trash=trash,
ids=ids,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    q: str | Unset = UNSET,
    kind: GetMediaKind | Unset = UNSET,
    trash: GetMediaTrash | Unset = UNSET,
    ids: str | Unset = UNSET,

) -> Error | MediaList | None:
    """ Read library or retained trash, with filters and exact IDs

     Reads current metadata and reserved-capacity accounting without billing initialization or contacting
    storage. Current state cannot attribute another request/person or prove physical cleanup. After
    uncertain trash/restore, read the exact id in active library and trash before an explicit new
    decision. Do not infer permission to invert an action. Requires the media:read permission (Read the
    media library and download files).

    Args:
        limit (int | Unset):
        cursor (str | Unset):
        q (str | Unset):
        kind (GetMediaKind | Unset):
        trash (GetMediaTrash | Unset):
        ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MediaList
     """


    return (await asyncio_detailed(
        client=client,
limit=limit,
cursor=cursor,
q=q,
kind=kind,
trash=trash,
ids=ids,

    )).parsed
