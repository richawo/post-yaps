from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="PostRhythmsIdArchiveBody")



@_attrs_define
class PostRhythmsIdArchiveBody:
    """ 
        Attributes:
            revision (int):
            archived (bool):
     """

    revision: int
    archived: bool





    def to_dict(self) -> dict[str, Any]:
        revision = self.revision

        archived = self.archived


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "revision": revision,
            "archived": archived,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        revision = d.pop("revision")

        archived = d.pop("archived")

        post_rhythms_id_archive_body = cls(
            revision=revision,
            archived=archived,
        )

        return post_rhythms_id_archive_body

