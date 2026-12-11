from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="Channel")



@_attrs_define
class Channel:
    """ 
        Attributes:
            id (str):
            provider (str):
            name (str):
            disabled (int): 1 when the account was disconnected.
            platform (str):
            needs_reconnect (bool):
     """

    id: str
    provider: str
    name: str
    disabled: int
    platform: str
    needs_reconnect: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        provider = self.provider

        name = self.name

        disabled = self.disabled

        platform = self.platform

        needs_reconnect = self.needs_reconnect


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "provider": provider,
            "name": name,
            "disabled": disabled,
            "platform": platform,
            "needsReconnect": needs_reconnect,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        provider = d.pop("provider")

        name = d.pop("name")

        disabled = d.pop("disabled")

        platform = d.pop("platform")

        needs_reconnect = d.pop("needsReconnect")

        channel = cls(
            id=id,
            provider=provider,
            name=name,
            disabled=disabled,
            platform=platform,
            needs_reconnect=needs_reconnect,
        )


        channel.additional_properties = d
        return channel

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
