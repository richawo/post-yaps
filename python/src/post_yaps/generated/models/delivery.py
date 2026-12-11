from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.delivery_state import DeliveryState
from typing import cast






T = TypeVar("T", bound="Delivery")



@_attrs_define
class Delivery:
    """ 
        Attributes:
            id (str):
            post_id (str):
            channel_id (str):
            state (DeliveryState): inbox is a TikTok handoff for the creator to finish, not publication.
            scheduled_at (int): Epoch milliseconds.
            message (None | str): The platform outcome or failure reason, when there is one.
            remote_id (None | str):
            remote_url (None | str):
            updated_at (int): Epoch milliseconds.
            submitted_at (int | None):
     """

    id: str
    post_id: str
    channel_id: str
    state: DeliveryState
    scheduled_at: int
    message: None | str
    remote_id: None | str
    remote_url: None | str
    updated_at: int
    submitted_at: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        post_id = self.post_id

        channel_id = self.channel_id

        state = self.state.value

        scheduled_at = self.scheduled_at

        message: None | str
        message = self.message

        remote_id: None | str
        remote_id = self.remote_id

        remote_url: None | str
        remote_url = self.remote_url

        updated_at = self.updated_at

        submitted_at: int | None
        submitted_at = self.submitted_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "postId": post_id,
            "channelId": channel_id,
            "state": state,
            "scheduledAt": scheduled_at,
            "message": message,
            "remoteId": remote_id,
            "remoteUrl": remote_url,
            "updatedAt": updated_at,
            "submittedAt": submitted_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        post_id = d.pop("postId")

        channel_id = d.pop("channelId")

        state = DeliveryState(d.pop("state"))




        scheduled_at = d.pop("scheduledAt")

        def _parse_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        message = _parse_message(d.pop("message"))


        def _parse_remote_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        remote_id = _parse_remote_id(d.pop("remoteId"))


        def _parse_remote_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        remote_url = _parse_remote_url(d.pop("remoteUrl"))


        updated_at = d.pop("updatedAt")

        def _parse_submitted_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        submitted_at = _parse_submitted_at(d.pop("submittedAt"))


        delivery = cls(
            id=id,
            post_id=post_id,
            channel_id=channel_id,
            state=state,
            scheduled_at=scheduled_at,
            message=message,
            remote_id=remote_id,
            remote_url=remote_url,
            updated_at=updated_at,
            submitted_at=submitted_at,
        )


        delivery.additional_properties = d
        return delivery

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
