from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_events_item import WebhookEventsItem
from typing import cast






T = TypeVar("T", bound="Webhook")



@_attrs_define
class Webhook:
    """ 
        Attributes:
            id (str):
            url (str):
            description (str):
            events (list[WebhookEventsItem]):
            created_at (int):
            disabled_at (int | None): Set after repeated delivery failures.
            consecutive_failures (int):
     """

    id: str
    url: str
    description: str
    events: list[WebhookEventsItem]
    created_at: int
    disabled_at: int | None
    consecutive_failures: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        url = self.url

        description = self.description

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.value
            events.append(events_item)



        created_at = self.created_at

        disabled_at: int | None
        disabled_at = self.disabled_at

        consecutive_failures = self.consecutive_failures


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "url": url,
            "description": description,
            "events": events,
            "createdAt": created_at,
            "disabledAt": disabled_at,
            "consecutiveFailures": consecutive_failures,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        url = d.pop("url")

        description = d.pop("description")

        events = []
        _events = d.pop("events")
        for events_item_data in (_events):
            events_item = WebhookEventsItem(events_item_data)



            events.append(events_item)


        created_at = d.pop("createdAt")

        def _parse_disabled_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        disabled_at = _parse_disabled_at(d.pop("disabledAt"))


        consecutive_failures = d.pop("consecutiveFailures")

        webhook = cls(
            id=id,
            url=url,
            description=description,
            events=events,
            created_at=created_at,
            disabled_at=disabled_at,
            consecutive_failures=consecutive_failures,
        )


        webhook.additional_properties = d
        return webhook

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
