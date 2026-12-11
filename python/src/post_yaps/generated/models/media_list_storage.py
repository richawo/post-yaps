from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="MediaListStorage")



@_attrs_define
class MediaListStorage:
    """ 
        Attributes:
            bytes_ (int):
            reserved_bytes (int):
            pending_cleanup_bytes (int):
            unconfirmed_bytes (int):
            unconfirmed_writer_count (int):
            trash_bytes (int):
            ready_count (int):
            accounting (str):
            limit_bytes (int):
     """

    bytes_: int
    reserved_bytes: int
    pending_cleanup_bytes: int
    unconfirmed_bytes: int
    unconfirmed_writer_count: int
    trash_bytes: int
    ready_count: int
    accounting: str
    limit_bytes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        reserved_bytes = self.reserved_bytes

        pending_cleanup_bytes = self.pending_cleanup_bytes

        unconfirmed_bytes = self.unconfirmed_bytes

        unconfirmed_writer_count = self.unconfirmed_writer_count

        trash_bytes = self.trash_bytes

        ready_count = self.ready_count

        accounting = self.accounting

        limit_bytes = self.limit_bytes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "bytes": bytes_,
            "reservedBytes": reserved_bytes,
            "pendingCleanupBytes": pending_cleanup_bytes,
            "unconfirmedBytes": unconfirmed_bytes,
            "unconfirmedWriterCount": unconfirmed_writer_count,
            "trashBytes": trash_bytes,
            "readyCount": ready_count,
            "accounting": accounting,
            "limitBytes": limit_bytes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        reserved_bytes = d.pop("reservedBytes")

        pending_cleanup_bytes = d.pop("pendingCleanupBytes")

        unconfirmed_bytes = d.pop("unconfirmedBytes")

        unconfirmed_writer_count = d.pop("unconfirmedWriterCount")

        trash_bytes = d.pop("trashBytes")

        ready_count = d.pop("readyCount")

        accounting = d.pop("accounting")

        limit_bytes = d.pop("limitBytes")

        media_list_storage = cls(
            bytes_=bytes_,
            reserved_bytes=reserved_bytes,
            pending_cleanup_bytes=pending_cleanup_bytes,
            unconfirmed_bytes=unconfirmed_bytes,
            unconfirmed_writer_count=unconfirmed_writer_count,
            trash_bytes=trash_bytes,
            ready_count=ready_count,
            accounting=accounting,
            limit_bytes=limit_bytes,
        )


        media_list_storage.additional_properties = d
        return media_list_storage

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
