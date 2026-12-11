from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PostMediaFromUrlBody")



@_attrs_define
class PostMediaFromUrlBody:
    """ 
        Attributes:
            url (str):
            name (str | Unset):
            width (int | Unset): Video only: width in pixels, used when the file header cannot be read.
            height (int | Unset): Video only: height in pixels, used when the file header cannot be read.
            duration (float | Unset): Video only: length in seconds, used when the file header cannot be read.
     """

    url: str
    name: str | Unset = UNSET
    width: int | Unset = UNSET
    height: int | Unset = UNSET
    duration: float | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        url = self.url

        name = self.name

        width = self.width

        height = self.height

        duration = self.duration


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "url": url,
        })
        if name is not UNSET:
            field_dict["name"] = name
        if width is not UNSET:
            field_dict["width"] = width
        if height is not UNSET:
            field_dict["height"] = height
        if duration is not UNSET:
            field_dict["duration"] = duration

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        name = d.pop("name", UNSET)

        width = d.pop("width", UNSET)

        height = d.pop("height", UNSET)

        duration = d.pop("duration", UNSET)

        post_media_from_url_body = cls(
            url=url,
            name=name,
            width=width,
            height=height,
            duration=duration,
        )

        return post_media_from_url_body

