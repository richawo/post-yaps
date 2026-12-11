from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="AccountFeedAccount")



@_attrs_define
class AccountFeedAccount:
    """ 
        Attributes:
            id (str):
            provider (str):
            platform (str):
            name (str):
            connected (bool):
            needs_reconnect (bool):
            metrics_supported (bool):
     """

    id: str
    provider: str
    platform: str
    name: str
    connected: bool
    needs_reconnect: bool
    metrics_supported: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        provider = self.provider

        platform = self.platform

        name = self.name

        connected = self.connected

        needs_reconnect = self.needs_reconnect

        metrics_supported = self.metrics_supported


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "provider": provider,
            "platform": platform,
            "name": name,
            "connected": connected,
            "needsReconnect": needs_reconnect,
            "metricsSupported": metrics_supported,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        provider = d.pop("provider")

        platform = d.pop("platform")

        name = d.pop("name")

        connected = d.pop("connected")

        needs_reconnect = d.pop("needsReconnect")

        metrics_supported = d.pop("metricsSupported")

        account_feed_account = cls(
            id=id,
            provider=provider,
            platform=platform,
            name=name,
            connected=connected,
            needs_reconnect=needs_reconnect,
            metrics_supported=metrics_supported,
        )


        account_feed_account.additional_properties = d
        return account_feed_account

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
