from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_insights_days import GetInsightsDays
from ...models.get_insights_format import GetInsightsFormat
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    format_: GetInsightsFormat | Unset = GetInsightsFormat.JSON,
    days: GetInsightsDays | Unset = UNSET,
    timezone: str | Unset = UNSET,
    channels: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_.value

    params["format"] = json_format_

    json_days: int | Unset = UNSET
    if not isinstance(days, Unset):
        json_days = days.value

    params["days"] = json_days

    params["timezone"] = timezone

    params["channels"] = channels


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/insights",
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
    format_: GetInsightsFormat | Unset = GetInsightsFormat.JSON,
    days: GetInsightsDays | Unset = UNSET,
    timezone: str | Unset = UNSET,
    channels: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Delivery analytics or a CSV report for 7 days to five years

     Date range uses scheduled dates. JSON totals cover every delivery in the range. daily holds one
    entry per day up to 90 days, per week from Monday for 365 days and per calendar month for 1825 days;
    range.bucket names the period. Engagement is the last collected cumulative platform count, not
    activity during the range. Missing measurements are null in JSON and blank in CSV. CSV includes
    collection timestamps and refresh status, neutralizes spreadsheet formulas and rejects ranges
    exceeding 5,000 deliveries with HTTP 413. Requires the posts:read permission (Read drafts,
    deliveries and preflight checks).

    Args:
        format_ (GetInsightsFormat | Unset):  Default: GetInsightsFormat.JSON.
        days (GetInsightsDays | Unset):
        timezone (str | Unset):
        channels (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        format_=format_,
days=days,
timezone=timezone,
channels=channels,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    format_: GetInsightsFormat | Unset = GetInsightsFormat.JSON,
    days: GetInsightsDays | Unset = UNSET,
    timezone: str | Unset = UNSET,
    channels: str | Unset = UNSET,

) -> Any | Error | None:
    """ Delivery analytics or a CSV report for 7 days to five years

     Date range uses scheduled dates. JSON totals cover every delivery in the range. daily holds one
    entry per day up to 90 days, per week from Monday for 365 days and per calendar month for 1825 days;
    range.bucket names the period. Engagement is the last collected cumulative platform count, not
    activity during the range. Missing measurements are null in JSON and blank in CSV. CSV includes
    collection timestamps and refresh status, neutralizes spreadsheet formulas and rejects ranges
    exceeding 5,000 deliveries with HTTP 413. Requires the posts:read permission (Read drafts,
    deliveries and preflight checks).

    Args:
        format_ (GetInsightsFormat | Unset):  Default: GetInsightsFormat.JSON.
        days (GetInsightsDays | Unset):
        timezone (str | Unset):
        channels (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        client=client,
format_=format_,
days=days,
timezone=timezone,
channels=channels,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    format_: GetInsightsFormat | Unset = GetInsightsFormat.JSON,
    days: GetInsightsDays | Unset = UNSET,
    timezone: str | Unset = UNSET,
    channels: str | Unset = UNSET,

) -> Response[Any | Error]:
    """ Delivery analytics or a CSV report for 7 days to five years

     Date range uses scheduled dates. JSON totals cover every delivery in the range. daily holds one
    entry per day up to 90 days, per week from Monday for 365 days and per calendar month for 1825 days;
    range.bucket names the period. Engagement is the last collected cumulative platform count, not
    activity during the range. Missing measurements are null in JSON and blank in CSV. CSV includes
    collection timestamps and refresh status, neutralizes spreadsheet formulas and rejects ranges
    exceeding 5,000 deliveries with HTTP 413. Requires the posts:read permission (Read drafts,
    deliveries and preflight checks).

    Args:
        format_ (GetInsightsFormat | Unset):  Default: GetInsightsFormat.JSON.
        days (GetInsightsDays | Unset):
        timezone (str | Unset):
        channels (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = _get_kwargs(
        format_=format_,
days=days,
timezone=timezone,
channels=channels,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    format_: GetInsightsFormat | Unset = GetInsightsFormat.JSON,
    days: GetInsightsDays | Unset = UNSET,
    timezone: str | Unset = UNSET,
    channels: str | Unset = UNSET,

) -> Any | Error | None:
    """ Delivery analytics or a CSV report for 7 days to five years

     Date range uses scheduled dates. JSON totals cover every delivery in the range. daily holds one
    entry per day up to 90 days, per week from Monday for 365 days and per calendar month for 1825 days;
    range.bucket names the period. Engagement is the last collected cumulative platform count, not
    activity during the range. Missing measurements are null in JSON and blank in CSV. CSV includes
    collection timestamps and refresh status, neutralizes spreadsheet formulas and rejects ranges
    exceeding 5,000 deliveries with HTTP 413. Requires the posts:read permission (Read drafts,
    deliveries and preflight checks).

    Args:
        format_ (GetInsightsFormat | Unset):  Default: GetInsightsFormat.JSON.
        days (GetInsightsDays | Unset):
        timezone (str | Unset):
        channels (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        client=client,
format_=format_,
days=days,
timezone=timezone,
channels=channels,

    )).parsed
