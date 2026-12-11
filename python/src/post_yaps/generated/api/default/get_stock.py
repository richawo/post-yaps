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
    q: str,
    page: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["q"] = q

    params["page"] = page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/stock",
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
    q: str,
    page: int | Unset = UNSET,

) -> Response[Any | Error]:
    """ Search reported stock-photo results from Openverse

     Requests the cc0,pdm filter, with 20 results per page and pages 1 to 12. Review the original source
    and applicable rights before use; returned labels are not a rights guarantee. A search result id is
    separate from a saved Post Yaps media id. Requires the media:read permission (Read the media library
    and download files).

    Args:
        q (str):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        q=q,
page=page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    q: str,
    page: int | Unset = UNSET,

) -> Any | Error | None:
    """ Search reported stock-photo results from Openverse

     Requests the cc0,pdm filter, with 20 results per page and pages 1 to 12. Review the original source
    and applicable rights before use; returned labels are not a rights guarantee. A search result id is
    separate from a saved Post Yaps media id. Requires the media:read permission (Read the media library
    and download files).

    Args:
        q (str):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,
q=q,
page=page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    q: str,
    page: int | Unset = UNSET,

) -> Response[Any | Error]:
    """ Search reported stock-photo results from Openverse

     Requests the cc0,pdm filter, with 20 results per page and pages 1 to 12. Review the original source
    and applicable rights before use; returned labels are not a rights guarantee. A search result id is
    separate from a saved Post Yaps media id. Requires the media:read permission (Read the media library
    and download files).

    Args:
        q (str):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        q=q,
page=page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    q: str,
    page: int | Unset = UNSET,

) -> Any | Error | None:
    """ Search reported stock-photo results from Openverse

     Requests the cc0,pdm filter, with 20 results per page and pages 1 to 12. Review the original source
    and applicable rights before use; returned labels are not a rights guarantee. A search result id is
    separate from a saved Post Yaps media id. Requires the media:read permission (Read the media library
    and download files).

    Args:
        q (str):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,
q=q,
page=page,

    )).parsed
