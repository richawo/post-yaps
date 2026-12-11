from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.put_rhythms_id_body import PutRhythmsIdBody
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: PutRhythmsIdBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/rhythms/{id}".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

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
    body: PutRhythmsIdBody,

) -> Response[Any | Error]:
    """ Create or edit a saved weekly posting rhythm at its current revision

     Caller chooses one UUID id in either hex case; IDs are stored and returned lowercase. Use revision 0
    to create, or the exact saved revision to edit an active rhythm. Supports 1 to 35 unique
    weekday/time slots, day 1 Monday through 7 Sunday, with HH:mm times and an IANA timezone. At most 50
    rhythms per workspace, including archived rhythms. An uncertain create can retry the same id and
    identical fields only while its saved revision is 1; do not generate another id. An uncertain edit
    or conflict requires reading /rhythms and comparing saved fields before a different action, without
    silently advancing revision. No Idempotency-Key is needed: the UUID and revision bind this command.
    Does not date, schedule or publish posts, and never repins backlog, feed-enrollment or automatic-
    planning references. Restore archived rhythms before editing. Requires the posts:write permission
    (Create and edit drafts).

    Args:
        id (UUID):
        body (PutRhythmsIdBody):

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
    body: PutRhythmsIdBody,

) -> Any | Error | None:
    """ Create or edit a saved weekly posting rhythm at its current revision

     Caller chooses one UUID id in either hex case; IDs are stored and returned lowercase. Use revision 0
    to create, or the exact saved revision to edit an active rhythm. Supports 1 to 35 unique
    weekday/time slots, day 1 Monday through 7 Sunday, with HH:mm times and an IANA timezone. At most 50
    rhythms per workspace, including archived rhythms. An uncertain create can retry the same id and
    identical fields only while its saved revision is 1; do not generate another id. An uncertain edit
    or conflict requires reading /rhythms and comparing saved fields before a different action, without
    silently advancing revision. No Idempotency-Key is needed: the UUID and revision bind this command.
    Does not date, schedule or publish posts, and never repins backlog, feed-enrollment or automatic-
    planning references. Restore archived rhythms before editing. Requires the posts:write permission
    (Create and edit drafts).

    Args:
        id (UUID):
        body (PutRhythmsIdBody):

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
    body: PutRhythmsIdBody,

) -> Response[Any | Error]:
    """ Create or edit a saved weekly posting rhythm at its current revision

     Caller chooses one UUID id in either hex case; IDs are stored and returned lowercase. Use revision 0
    to create, or the exact saved revision to edit an active rhythm. Supports 1 to 35 unique
    weekday/time slots, day 1 Monday through 7 Sunday, with HH:mm times and an IANA timezone. At most 50
    rhythms per workspace, including archived rhythms. An uncertain create can retry the same id and
    identical fields only while its saved revision is 1; do not generate another id. An uncertain edit
    or conflict requires reading /rhythms and comparing saved fields before a different action, without
    silently advancing revision. No Idempotency-Key is needed: the UUID and revision bind this command.
    Does not date, schedule or publish posts, and never repins backlog, feed-enrollment or automatic-
    planning references. Restore archived rhythms before editing. Requires the posts:write permission
    (Create and edit drafts).

    Args:
        id (UUID):
        body (PutRhythmsIdBody):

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
    body: PutRhythmsIdBody,

) -> Any | Error | None:
    """ Create or edit a saved weekly posting rhythm at its current revision

     Caller chooses one UUID id in either hex case; IDs are stored and returned lowercase. Use revision 0
    to create, or the exact saved revision to edit an active rhythm. Supports 1 to 35 unique
    weekday/time slots, day 1 Monday through 7 Sunday, with HH:mm times and an IANA timezone. At most 50
    rhythms per workspace, including archived rhythms. An uncertain create can retry the same id and
    identical fields only while its saved revision is 1; do not generate another id. An uncertain edit
    or conflict requires reading /rhythms and comparing saved fields before a different action, without
    silently advancing revision. No Idempotency-Key is needed: the UUID and revision bind this command.
    Does not date, schedule or publish posts, and never repins backlog, feed-enrollment or automatic-
    planning references. Restore archived rhythms before editing. Requires the posts:write permission
    (Create and edit drafts).

    Args:
        id (UUID):
        body (PutRhythmsIdBody):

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
