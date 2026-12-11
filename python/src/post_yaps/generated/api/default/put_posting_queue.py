from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.put_posting_queue_body import PutPostingQueueBody
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: PutPostingQueueBody,
    idempotency_key: UUID,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/posting-queue",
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
    body: PutPostingQueueBody,
    idempotency_key: UUID,

) -> Response[Any | Error]:
    """ Explicitly replace up to 20 ordered undated draft references

     Use revision 0 only when no backlog exists, otherwise its saved revision and the current saved
    rhythm revision. Requires current owner access and posts:write, with the product-start check when
    trial billing is enforced. This check alone does not establish current-period or expiry enforcement.
    Does not alter content, approvals, dates or deliveries. Stale references or revisions conflict.
    Reuse Idempotency-Key only for the same retry; reread the queue after an uncertain response before
    different changes. Requires the posts:write permission (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PutPostingQueueBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: PutPostingQueueBody,
    idempotency_key: UUID,

) -> Any | Error | None:
    """ Explicitly replace up to 20 ordered undated draft references

     Use revision 0 only when no backlog exists, otherwise its saved revision and the current saved
    rhythm revision. Requires current owner access and posts:write, with the product-start check when
    trial billing is enforced. This check alone does not establish current-period or expiry enforcement.
    Does not alter content, approvals, dates or deliveries. Stale references or revisions conflict.
    Reuse Idempotency-Key only for the same retry; reread the queue after an uncertain response before
    different changes. Requires the posts:write permission (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PutPostingQueueBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PutPostingQueueBody,
    idempotency_key: UUID,

) -> Response[Any | Error]:
    """ Explicitly replace up to 20 ordered undated draft references

     Use revision 0 only when no backlog exists, otherwise its saved revision and the current saved
    rhythm revision. Requires current owner access and posts:write, with the product-start check when
    trial billing is enforced. This check alone does not establish current-period or expiry enforcement.
    Does not alter content, approvals, dates or deliveries. Stale references or revisions conflict.
    Reuse Idempotency-Key only for the same retry; reread the queue after an uncertain response before
    different changes. Requires the posts:write permission (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PutPostingQueueBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PutPostingQueueBody,
    idempotency_key: UUID,

) -> Any | Error | None:
    """ Explicitly replace up to 20 ordered undated draft references

     Use revision 0 only when no backlog exists, otherwise its saved revision and the current saved
    rhythm revision. Requires current owner access and posts:write, with the product-start check when
    trial billing is enforced. This check alone does not establish current-period or expiry enforcement.
    Does not alter content, approvals, dates or deliveries. Stale references or revisions conflict.
    Reuse Idempotency-Key only for the same retry; reread the queue after an uncertain response before
    different changes. Requires the posts:write permission (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PutPostingQueueBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
