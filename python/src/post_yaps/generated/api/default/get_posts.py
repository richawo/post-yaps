from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_posts_planned import GetPostsPlanned
from ...models.get_posts_post_state import GetPostsPostState
from ...models.get_posts_status import GetPostsStatus
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    kind: str | Unset = UNSET,
    post_state: GetPostsPostState | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    delivery_cursor: str | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    status: GetPostsStatus | Unset = UNSET,
    channels: str | Unset = UNSET,
    planned: GetPostsPlanned | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["kind"] = kind

    json_post_state: str | Unset = UNSET
    if not isinstance(post_state, Unset):
        json_post_state = post_state.value

    params["postState"] = json_post_state

    params["q"] = q

    params["limit"] = limit

    params["cursor"] = cursor

    params["deliveryCursor"] = delivery_cursor

    params["from"] = from_

    params["to"] = to

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["channels"] = channels

    json_planned: str | Unset = UNSET
    if not isinstance(planned, Unset):
        json_planned = planned.value

    params["planned"] = json_planned


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/posts",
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
    kind: str | Unset = UNSET,
    post_state: GetPostsPostState | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    delivery_cursor: str | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    status: GetPostsStatus | Unset = UNSET,
    channels: str | Unset = UNSET,
    planned: GetPostsPlanned | Unset = UNSET,

) -> Response[Any | Error]:
    """ List drafts and deliveries with filters and cursors

     Requires the posts:read permission (Read drafts, deliveries and preflight checks).

    Args:
        kind (str | Unset):
        post_state (GetPostsPostState | Unset):
        q (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        delivery_cursor (str | Unset):
        from_ (int | Unset):
        to (int | Unset):
        status (GetPostsStatus | Unset):
        channels (str | Unset):
        planned (GetPostsPlanned | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        kind=kind,
post_state=post_state,
q=q,
limit=limit,
cursor=cursor,
delivery_cursor=delivery_cursor,
from_=from_,
to=to,
status=status,
channels=channels,
planned=planned,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    post_state: GetPostsPostState | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    delivery_cursor: str | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    status: GetPostsStatus | Unset = UNSET,
    channels: str | Unset = UNSET,
    planned: GetPostsPlanned | Unset = UNSET,

) -> Any | Error | None:
    """ List drafts and deliveries with filters and cursors

     Requires the posts:read permission (Read drafts, deliveries and preflight checks).

    Args:
        kind (str | Unset):
        post_state (GetPostsPostState | Unset):
        q (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        delivery_cursor (str | Unset):
        from_ (int | Unset):
        to (int | Unset):
        status (GetPostsStatus | Unset):
        channels (str | Unset):
        planned (GetPostsPlanned | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,
kind=kind,
post_state=post_state,
q=q,
limit=limit,
cursor=cursor,
delivery_cursor=delivery_cursor,
from_=from_,
to=to,
status=status,
channels=channels,
planned=planned,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    post_state: GetPostsPostState | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    delivery_cursor: str | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    status: GetPostsStatus | Unset = UNSET,
    channels: str | Unset = UNSET,
    planned: GetPostsPlanned | Unset = UNSET,

) -> Response[Any | Error]:
    """ List drafts and deliveries with filters and cursors

     Requires the posts:read permission (Read drafts, deliveries and preflight checks).

    Args:
        kind (str | Unset):
        post_state (GetPostsPostState | Unset):
        q (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        delivery_cursor (str | Unset):
        from_ (int | Unset):
        to (int | Unset):
        status (GetPostsStatus | Unset):
        channels (str | Unset):
        planned (GetPostsPlanned | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        kind=kind,
post_state=post_state,
q=q,
limit=limit,
cursor=cursor,
delivery_cursor=delivery_cursor,
from_=from_,
to=to,
status=status,
channels=channels,
planned=planned,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    post_state: GetPostsPostState | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    delivery_cursor: str | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    status: GetPostsStatus | Unset = UNSET,
    channels: str | Unset = UNSET,
    planned: GetPostsPlanned | Unset = UNSET,

) -> Any | Error | None:
    """ List drafts and deliveries with filters and cursors

     Requires the posts:read permission (Read drafts, deliveries and preflight checks).

    Args:
        kind (str | Unset):
        post_state (GetPostsPostState | Unset):
        q (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        delivery_cursor (str | Unset):
        from_ (int | Unset):
        to (int | Unset):
        status (GetPostsStatus | Unset):
        channels (str | Unset):
        planned (GetPostsPlanned | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,
kind=kind,
post_state=post_state,
q=q,
limit=limit,
cursor=cursor,
delivery_cursor=delivery_cursor,
from_=from_,
to=to,
status=status,
channels=channels,
planned=planned,

    )).parsed
