from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_media_body_mime import PostMediaBodyMime
from ..types import UNSET, Unset






T = TypeVar("T", bound="PostMediaBody")



@_attrs_define
class PostMediaBody:
    """ 
        Attributes:
            mime (PostMediaBodyMime):
            bytes_ (int):
            width (int):
            height (int):
            name (str | Unset):
            duration (float | Unset): Length in seconds. Required for video/mp4.
     """

    mime: PostMediaBodyMime
    bytes_: int
    width: int
    height: int
    name: str | Unset = UNSET
    duration: float | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        mime = self.mime.value

        bytes_ = self.bytes_

        width = self.width

        height = self.height

        name = self.name

        duration = self.duration


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "mime": mime,
            "bytes": bytes_,
            "width": width,
            "height": height,
        })
        if name is not UNSET:
            field_dict["name"] = name
        if duration is not UNSET:
            field_dict["duration"] = duration

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mime = PostMediaBodyMime(d.pop("mime"))




        bytes_ = d.pop("bytes")

        width = d.pop("width")

        height = d.pop("height")

        name = d.pop("name", UNSET)

        duration = d.pop("duration", UNSET)

        post_media_body = cls(
            mime=mime,
            bytes_=bytes_,
            width=width,
            height=height,
            name=name,
            duration=duration,
        )

        return post_media_body

