from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID






T = TypeVar("T", bound="PostPostsScheduleBatchBodyItemsItem")



@_attrs_define
class PostPostsScheduleBatchBodyItemsItem:
    """ 
        Attributes:
            id (UUID):
            revision (int):
     """

    id: UUID
    revision: int





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        revision = self.revision


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "revision": revision,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        revision = d.pop("revision")

        post_posts_schedule_batch_body_items_item = cls(
            id=id,
            revision=revision,
        )

        return post_posts_schedule_batch_body_items_item

