from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_captions_assist_body_mode import PostCaptionsAssistBodyMode






T = TypeVar("T", bound="PostCaptionsAssistBody")



@_attrs_define
class PostCaptionsAssistBody:
    """ 
        Attributes:
            mode (PostCaptionsAssistBodyMode):
            caption (str):
            instruction (str):
     """

    mode: PostCaptionsAssistBodyMode
    caption: str
    instruction: str





    def to_dict(self) -> dict[str, Any]:
        mode = self.mode.value

        caption = self.caption

        instruction = self.instruction


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "mode": mode,
            "caption": caption,
            "instruction": instruction,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mode = PostCaptionsAssistBodyMode(d.pop("mode"))




        caption = d.pop("caption")

        instruction = d.pop("instruction")

        post_captions_assist_body = cls(
            mode=mode,
            caption=caption,
            instruction=instruction,
        )

        return post_captions_assist_body

