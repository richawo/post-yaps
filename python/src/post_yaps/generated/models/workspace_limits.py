from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="WorkspaceLimits")



@_attrs_define
class WorkspaceLimits:
    """ 
        Attributes:
            drafts_per_import (int):
            items_per_schedule (int):
            media_per_post (int):
            url_import_max_bytes (int):
            url_import_max_video_bytes (int):
            schedule_window (str):
     """

    drafts_per_import: int
    items_per_schedule: int
    media_per_post: int
    url_import_max_bytes: int
    url_import_max_video_bytes: int
    schedule_window: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        drafts_per_import = self.drafts_per_import

        items_per_schedule = self.items_per_schedule

        media_per_post = self.media_per_post

        url_import_max_bytes = self.url_import_max_bytes

        url_import_max_video_bytes = self.url_import_max_video_bytes

        schedule_window = self.schedule_window


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "draftsPerImport": drafts_per_import,
            "itemsPerSchedule": items_per_schedule,
            "mediaPerPost": media_per_post,
            "urlImportMaxBytes": url_import_max_bytes,
            "urlImportMaxVideoBytes": url_import_max_video_bytes,
            "scheduleWindow": schedule_window,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        drafts_per_import = d.pop("draftsPerImport")

        items_per_schedule = d.pop("itemsPerSchedule")

        media_per_post = d.pop("mediaPerPost")

        url_import_max_bytes = d.pop("urlImportMaxBytes")

        url_import_max_video_bytes = d.pop("urlImportMaxVideoBytes")

        schedule_window = d.pop("scheduleWindow")

        workspace_limits = cls(
            drafts_per_import=drafts_per_import,
            items_per_schedule=items_per_schedule,
            media_per_post=media_per_post,
            url_import_max_bytes=url_import_max_bytes,
            url_import_max_video_bytes=url_import_max_video_bytes,
            schedule_window=schedule_window,
        )


        workspace_limits.additional_properties = d
        return workspace_limits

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
