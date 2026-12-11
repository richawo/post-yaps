from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.platform_setting_type import PlatformSettingType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PlatformSetting")



@_attrs_define
class PlatformSetting:
    """ 
        Attributes:
            key (str):
            type_ (PlatformSettingType):
            required (bool):
            default (Any):
            note (str):
            values (list[str] | Unset):
     """

    key: str
    type_: PlatformSettingType
    required: bool
    default: Any
    note: str
    values: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        key = self.key

        type_ = self.type_.value

        required = self.required

        default = self.default

        note = self.note

        values: list[str] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "key": key,
            "type": type_,
            "required": required,
            "default": default,
            "note": note,
        })
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        type_ = PlatformSettingType(d.pop("type"))




        required = d.pop("required")

        default = d.pop("default")

        note = d.pop("note")

        values = cast(list[str], d.pop("values", UNSET))


        platform_setting = cls(
            key=key,
            type_=type_,
            required=required,
            default=default,
            note=note,
            values=values,
        )


        platform_setting.additional_properties = d
        return platform_setting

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
