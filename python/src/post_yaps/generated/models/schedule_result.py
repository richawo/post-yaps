from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from typing import Literal, cast






T = TypeVar("T", bound="ScheduleResult")



@_attrs_define
class ScheduleResult:
    """ 
        Attributes:
            kind (Literal['schedule']):
            count (int):
            post_ids (list[str]):
     """

    kind: Literal['schedule']
    count: int
    post_ids: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        count = self.count

        post_ids = self.post_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "count": count,
            "postIds": post_ids,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal['schedule'] , d.pop("kind"))
        if kind != 'schedule':
            raise ValueError(f"kind must match const 'schedule', got '{kind}'")

        count = d.pop("count")

        post_ids = cast(list[str], d.pop("postIds"))


        schedule_result = cls(
            kind=kind,
            count=count,
            post_ids=post_ids,
        )


        schedule_result.additional_properties = d
        return schedule_result

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
