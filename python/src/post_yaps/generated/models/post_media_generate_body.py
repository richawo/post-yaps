from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_media_generate_body_aspect import PostMediaGenerateBodyAspect
from ..types import UNSET, Unset






T = TypeVar("T", bound="PostMediaGenerateBody")



@_attrs_define
class PostMediaGenerateBody:
    """ 
        Attributes:
            prompt (str):
            aspect (PostMediaGenerateBodyAspect | Unset):
     """

    prompt: str
    aspect: PostMediaGenerateBodyAspect | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        prompt = self.prompt

        aspect: str | Unset = UNSET
        if not isinstance(self.aspect, Unset):
            aspect = self.aspect.value



        field_dict: dict[str, Any] = {}

        field_dict.update({
            "prompt": prompt,
        })
        if aspect is not UNSET:
            field_dict["aspect"] = aspect

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prompt = d.pop("prompt")

        _aspect = d.pop("aspect", UNSET)
        aspect: PostMediaGenerateBodyAspect | Unset
        if isinstance(_aspect,  Unset):
            aspect = UNSET
        else:
            aspect = PostMediaGenerateBodyAspect(_aspect)




        post_media_generate_body = cls(
            prompt=prompt,
            aspect=aspect,
        )

        return post_media_generate_body

