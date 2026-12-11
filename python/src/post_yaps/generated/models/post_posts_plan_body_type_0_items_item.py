from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID






T = TypeVar("T", bound="PostPostsPlanBodyType0ItemsItem")



@_attrs_define
class PostPostsPlanBodyType0ItemsItem:
    """ 
        Attributes:
            id (UUID):
            revision (int):
            scheduled_at (str):
     """

    id: UUID
    revision: int
    scheduled_at: str





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        revision = self.revision

        scheduled_at = self.scheduled_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "revision": revision,
            "scheduledAt": scheduled_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        revision = d.pop("revision")

        scheduled_at = d.pop("scheduledAt")

        post_posts_plan_body_type_0_items_item = cls(
            id=id,
            revision=revision,
            scheduled_at=scheduled_at,
        )

        return post_posts_plan_body_type_0_items_item

