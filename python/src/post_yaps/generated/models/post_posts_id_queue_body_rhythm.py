from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID






T = TypeVar("T", bound="PostPostsIdQueueBodyRhythm")



@_attrs_define
class PostPostsIdQueueBodyRhythm:
    """ A saved rhythm covering every account on the post. Omit for the default: the most specific active rhythm covering
    them, then the backlog rhythm.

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

        post_posts_id_queue_body_rhythm = cls(
            id=id,
            revision=revision,
        )

        return post_posts_id_queue_body_rhythm

