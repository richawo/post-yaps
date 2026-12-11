from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.workspace_key_scopes_item import WorkspaceKeyScopesItem
from typing import cast






T = TypeVar("T", bound="WorkspaceKey")



@_attrs_define
class WorkspaceKey:
    """ 
        Attributes:
            name (str):
            scopes (list[WorkspaceKeyScopesItem]):
            expires_at (int): Epoch milliseconds.
     """

    name: str
    scopes: list[WorkspaceKeyScopesItem]
    expires_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item = scopes_item_data.value
            scopes.append(scopes_item)



        expires_at = self.expires_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "scopes": scopes,
            "expiresAt": expires_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in (_scopes):
            scopes_item = WorkspaceKeyScopesItem(scopes_item_data)



            scopes.append(scopes_item)


        expires_at = d.pop("expiresAt")

        workspace_key = cls(
            name=name,
            scopes=scopes,
            expires_at=expires_at,
        )


        workspace_key.additional_properties = d
        return workspace_key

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
