from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="WorkspacePolicy")



@_attrs_define
class WorkspacePolicy:
    """ 
        Attributes:
            approval_required (bool):
            publishing_paused (bool):
            note (str):
     """

    approval_required: bool
    publishing_paused: bool
    note: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        approval_required = self.approval_required

        publishing_paused = self.publishing_paused

        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "approvalRequired": approval_required,
            "publishingPaused": publishing_paused,
            "note": note,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        approval_required = d.pop("approvalRequired")

        publishing_paused = d.pop("publishingPaused")

        note = d.pop("note")

        workspace_policy = cls(
            approval_required=approval_required,
            publishing_paused=publishing_paused,
            note=note,
        )


        workspace_policy.additional_properties = d
        return workspace_policy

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
