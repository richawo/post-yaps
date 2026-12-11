from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_analytics import PostAnalytics
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/posts/{id}/analytics".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostAnalytics | None:
    if response.status_code == 200:
        response_200 = PostAnalytics.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostAnalytics]:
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

) -> Response[Error | PostAnalytics]:
    """ Latest retained delivery metrics for one post (up to 100 entries)

     Up to 100 retained delivery entries, ordered by scheduledAt then deliveryId ascending. Each entry
    retains deliveryId and channelId. No pagination cursor or total-count indicator is returned, so 100
    entries does not establish completeness. Each entry includes state, scheduledAt, publishedAt,
    remoteUrl, metricsSupported and metrics (views, likes, comments, shares, collectedAt). Counts are
    cumulative from the last collection and null when unavailable. Makes no platform call. Use
    /insights/history for the time series of one delivery. Requires the posts:read permission (Read
    drafts, deliveries and preflight checks).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostAnalytics]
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

) -> Error | PostAnalytics | None:
    """ Latest retained delivery metrics for one post (up to 100 entries)

     Up to 100 retained delivery entries, ordered by scheduledAt then deliveryId ascending. Each entry
    retains deliveryId and channelId. No pagination cursor or total-count indicator is returned, so 100
    entries does not establish completeness. Each entry includes state, scheduledAt, publishedAt,
    remoteUrl, metricsSupported and metrics (views, likes, comments, shares, collectedAt). Counts are
    cumulative from the last collection and null when unavailable. Makes no platform call. Use
    /insights/history for the time series of one delivery. Requires the posts:read permission (Read
    drafts, deliveries and preflight checks).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostAnalytics
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | PostAnalytics]:
    """ Latest retained delivery metrics for one post (up to 100 entries)

     Up to 100 retained delivery entries, ordered by scheduledAt then deliveryId ascending. Each entry
    retains deliveryId and channelId. No pagination cursor or total-count indicator is returned, so 100
    entries does not establish completeness. Each entry includes state, scheduledAt, publishedAt,
    remoteUrl, metricsSupported and metrics (views, likes, comments, shares, collectedAt). Counts are
    cumulative from the last collection and null when unavailable. Makes no platform call. Use
    /insights/history for the time series of one delivery. Requires the posts:read permission (Read
    drafts, deliveries and preflight checks).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostAnalytics]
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

) -> Error | PostAnalytics | None:
    """ Latest retained delivery metrics for one post (up to 100 entries)

     Up to 100 retained delivery entries, ordered by scheduledAt then deliveryId ascending. Each entry
    retains deliveryId and channelId. No pagination cursor or total-count indicator is returned, so 100
    entries does not establish completeness. Each entry includes state, scheduledAt, publishedAt,
    remoteUrl, metricsSupported and metrics (views, likes, comments, shares, collectedAt). Counts are
    cumulative from the last collection and null when unavailable. Makes no platform call. Use
    /insights/history for the time series of one delivery. Requires the posts:read permission (Read
    drafts, deliveries and preflight checks).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostAnalytics
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
