from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="PutRhythmsIdBodySlotsItem")



@_attrs_define
class PutRhythmsIdBodySlotsItem:
    """ 
        Attributes:
            day (int):
            time (str):
     """

    day: int
    time: str





    def to_dict(self) -> dict[str, Any]:
        day = self.day

        time = self.time


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "day": day,
            "time": time,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day = d.pop("day")

        time = d.pop("time")

        put_rhythms_id_body_slots_item = cls(
            day=day,
            time=time,
        )

        return put_rhythms_id_body_slots_item

