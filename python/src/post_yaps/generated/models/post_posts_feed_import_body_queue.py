from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="PostPostsFeedImportBodyQueue")



@_attrs_define
class PostPostsFeedImportBodyQueue:
    """ 
        Attributes:
            revision (int):
     """

    revision: int





    def to_dict(self) -> dict[str, Any]:
        revision = self.revision


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "revision": revision,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        revision = d.pop("revision")

        post_posts_feed_import_body_queue = cls(
            revision=revision,
        )

        return post_posts_feed_import_body_queue

