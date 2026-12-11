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
from uuid import UUID
import datetime



def _get_kwargs(
    id: UUID,
    *,
    revision: int,
    from_: datetime.datetime,
    count: int,
    exclude_posts: list[UUID] | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["revision"] = revision

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    params["count"] = count

    json_exclude_posts: list[str] | Unset = UNSET
    if not isinstance(exclude_posts, Unset):
        json_exclude_posts = []
        for exclude_posts_item_data in exclude_posts:
            exclude_posts_item = str(exclude_posts_item_data)
            json_exclude_posts.append(exclude_posts_item)


    params["excludePosts"] = json_exclude_posts


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/rhythms/{id}/preview".format(id=quote(str(id), safe=""),),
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
    revision: int,
    from_: datetime.datetime,
    count: int,
    exclude_posts: list[UUID] | Unset = UNSET,

) -> Response[Any | Error]:
    """ Preview draft times from a saved rhythm without changing content or scheduling

     Requires the current saved revision and an explicit ISO starting instant with Z or UTC offset,
    between one minute and 366 days from now. Returns 1 to 20 UTC times and the saved rhythm. Skips
    occupied workspace slots. A clock-change gap moves a local slot forward by the gap; a repeated local
    time uses its first occurrence. Exclude up to 20 draft IDs using a comma-separated excludePosts
    query. Does not reserve slots, create content, write audits or schedule publication. Re-read and
    preview after a conflict. Requires the posts:read permission (Read drafts, deliveries and preflight
    checks).

    Args:
        id (UUID):
        revision (int):
        from_ (datetime.datetime):
        count (int):
        exclude_posts (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
revision=revision,
from_=from_,
count=count,
exclude_posts=exclude_posts,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    revision: int,
    from_: datetime.datetime,
    count: int,
    exclude_posts: list[UUID] | Unset = UNSET,

) -> Any | Error | None:
    """ Preview draft times from a saved rhythm without changing content or scheduling

     Requires the current saved revision and an explicit ISO starting instant with Z or UTC offset,
    between one minute and 366 days from now. Returns 1 to 20 UTC times and the saved rhythm. Skips
    occupied workspace slots. A clock-change gap moves a local slot forward by the gap; a repeated local
    time uses its first occurrence. Exclude up to 20 draft IDs using a comma-separated excludePosts
    query. Does not reserve slots, create content, write audits or schedule publication. Re-read and
    preview after a conflict. Requires the posts:read permission (Read drafts, deliveries and preflight
    checks).

    Args:
        id (UUID):
        revision (int):
        from_ (datetime.datetime):
        count (int):
        exclude_posts (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        id=id,
client=client,
revision=revision,
from_=from_,
count=count,
exclude_posts=exclude_posts,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    revision: int,
    from_: datetime.datetime,
    count: int,
    exclude_posts: list[UUID] | Unset = UNSET,

) -> Response[Any | Error]:
    """ Preview draft times from a saved rhythm without changing content or scheduling

     Requires the current saved revision and an explicit ISO starting instant with Z or UTC offset,
    between one minute and 366 days from now. Returns 1 to 20 UTC times and the saved rhythm. Skips
    occupied workspace slots. A clock-change gap moves a local slot forward by the gap; a repeated local
    time uses its first occurrence. Exclude up to 20 draft IDs using a comma-separated excludePosts
    query. Does not reserve slots, create content, write audits or schedule publication. Re-read and
    preview after a conflict. Requires the posts:read permission (Read drafts, deliveries and preflight
    checks).

    Args:
        id (UUID):
        revision (int):
        from_ (datetime.datetime):
        count (int):
        exclude_posts (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        id=id,
revision=revision,
from_=from_,
count=count,
exclude_posts=exclude_posts,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    revision: int,
    from_: datetime.datetime,
    count: int,
    exclude_posts: list[UUID] | Unset = UNSET,

) -> Any | Error | None:
    """ Preview draft times from a saved rhythm without changing content or scheduling

     Requires the current saved revision and an explicit ISO starting instant with Z or UTC offset,
    between one minute and 366 days from now. Returns 1 to 20 UTC times and the saved rhythm. Skips
    occupied workspace slots. A clock-change gap moves a local slot forward by the gap; a repeated local
    time uses its first occurrence. Exclude up to 20 draft IDs using a comma-separated excludePosts
    query. Does not reserve slots, create content, write audits or schedule publication. Re-read and
    preview after a conflict. Requires the posts:read permission (Read drafts, deliveries and preflight
    checks).

    Args:
        id (UUID):
        revision (int):
        from_ (datetime.datetime):
        count (int):
        exclude_posts (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        id=id,
client=client,
revision=revision,
from_=from_,
count=count,
exclude_posts=exclude_posts,

    )).parsed
