from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_posts_plan_body_type_0 import PostPostsPlanBodyType0
from ...models.post_posts_plan_body_type_1 import PostPostsPlanBodyType1
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: PostPostsPlanBodyType0 | PostPostsPlanBodyType1,
    idempotency_key: UUID,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/posts/plan",
    }

    
    if isinstance(body, PostPostsPlanBodyType0):
        _kwargs["json"] = body.to_dict()
    else:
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
    body: PostPostsPlanBodyType0 | PostPostsPlanBodyType1,
    idempotency_key: UUID,

) -> Response[Any | Error]:
    """ Save or explicitly clear planned draft times (does not schedule)

     To apply a saved posting rhythm, include its previewed id and revision as rhythm, plus the returned
    times and timezone. To consume a saved backlog, include queue.revision and its entire ordered
    enrolled draft list. Planning drains the backlog but leaves posts as drafts, requiring fresh
    approval for changed revisions. Alternatively, send only clearPlannedDates:true and 1 to 20 current
    draft ID/revision references in items, with a UUID Idempotency-Key. Clearing preserves content,
    media, targets and timezone; only dated drafts increment revision. It changes no deliveries, backlog
    references or automation consent. The original clear receipt replays without clearing later edits.
    Stale or scheduled cohorts reject atomically. Retry only the identical payload or read current
    drafts before a different request. Neither operation publishes.Requires the posts:write permission
    (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PostPostsPlanBodyType0 | PostPostsPlanBodyType1):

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
    body: PostPostsPlanBodyType0 | PostPostsPlanBodyType1,
    idempotency_key: UUID,

) -> Any | Error | None:
    """ Save or explicitly clear planned draft times (does not schedule)

     To apply a saved posting rhythm, include its previewed id and revision as rhythm, plus the returned
    times and timezone. To consume a saved backlog, include queue.revision and its entire ordered
    enrolled draft list. Planning drains the backlog but leaves posts as drafts, requiring fresh
    approval for changed revisions. Alternatively, send only clearPlannedDates:true and 1 to 20 current
    draft ID/revision references in items, with a UUID Idempotency-Key. Clearing preserves content,
    media, targets and timezone; only dated drafts increment revision. It changes no deliveries, backlog
    references or automation consent. The original clear receipt replays without clearing later edits.
    Stale or scheduled cohorts reject atomically. Retry only the identical payload or read current
    drafts before a different request. Neither operation publishes.Requires the posts:write permission
    (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PostPostsPlanBodyType0 | PostPostsPlanBodyType1):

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
    body: PostPostsPlanBodyType0 | PostPostsPlanBodyType1,
    idempotency_key: UUID,

) -> Response[Any | Error]:
    """ Save or explicitly clear planned draft times (does not schedule)

     To apply a saved posting rhythm, include its previewed id and revision as rhythm, plus the returned
    times and timezone. To consume a saved backlog, include queue.revision and its entire ordered
    enrolled draft list. Planning drains the backlog but leaves posts as drafts, requiring fresh
    approval for changed revisions. Alternatively, send only clearPlannedDates:true and 1 to 20 current
    draft ID/revision references in items, with a UUID Idempotency-Key. Clearing preserves content,
    media, targets and timezone; only dated drafts increment revision. It changes no deliveries, backlog
    references or automation consent. The original clear receipt replays without clearing later edits.
    Stale or scheduled cohorts reject atomically. Retry only the identical payload or read current
    drafts before a different request. Neither operation publishes.Requires the posts:write permission
    (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PostPostsPlanBodyType0 | PostPostsPlanBodyType1):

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
    body: PostPostsPlanBodyType0 | PostPostsPlanBodyType1,
    idempotency_key: UUID,

) -> Any | Error | None:
    """ Save or explicitly clear planned draft times (does not schedule)

     To apply a saved posting rhythm, include its previewed id and revision as rhythm, plus the returned
    times and timezone. To consume a saved backlog, include queue.revision and its entire ordered
    enrolled draft list. Planning drains the backlog but leaves posts as drafts, requiring fresh
    approval for changed revisions. Alternatively, send only clearPlannedDates:true and 1 to 20 current
    draft ID/revision references in items, with a UUID Idempotency-Key. Clearing preserves content,
    media, targets and timezone; only dated drafts increment revision. It changes no deliveries, backlog
    references or automation consent. The original clear receipt replays without clearing later edits.
    Stale or scheduled cohorts reject atomically. Retry only the identical payload or read current
    drafts before a different request. Neither operation publishes.Requires the posts:write permission
    (Create and edit drafts).

    Args:
        idempotency_key (UUID):
        body (PostPostsPlanBodyType0 | PostPostsPlanBodyType1):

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
