from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.imported_media_kind import ImportedMediaKind
from ..models.imported_media_mime import ImportedMediaMime
from ..types import UNSET, Unset
from typing import Literal, cast






T = TypeVar("T", bound="ImportedMedia")



@_attrs_define
class ImportedMedia:
    """ 
        Attributes:
            id (str):
            name (str):
            mime (ImportedMediaMime):
            bytes_ (int):
            kind (ImportedMediaKind):
            width (int):
            height (int):
            state (Literal['ready']):
            created_at (int):
            next_ (str):
            duration (float | Unset): Video length in seconds. Present for video only.
     """

    id: str
    name: str
    mime: ImportedMediaMime
    bytes_: int
    kind: ImportedMediaKind
    width: int
    height: int
    state: Literal['ready']
    created_at: int
    next_: str
    duration: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        mime = self.mime.value

        bytes_ = self.bytes_

        kind = self.kind.value

        width = self.width

        height = self.height

        state = self.state

        created_at = self.created_at

        next_ = self.next_

        duration = self.duration


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "mime": mime,
            "bytes": bytes_,
            "kind": kind,
            "width": width,
            "height": height,
            "state": state,
            "createdAt": created_at,
            "next": next_,
        })
        if duration is not UNSET:
            field_dict["duration"] = duration

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        mime = ImportedMediaMime(d.pop("mime"))




        bytes_ = d.pop("bytes")

        kind = ImportedMediaKind(d.pop("kind"))




        width = d.pop("width")

        height = d.pop("height")

        state = cast(Literal['ready'] , d.pop("state"))
        if state != 'ready':
            raise ValueError(f"state must match const 'ready', got '{state}'")

        created_at = d.pop("createdAt")

        next_ = d.pop("next")

        duration = d.pop("duration", UNSET)

        imported_media = cls(
            id=id,
            name=name,
            mime=mime,
            bytes_=bytes_,
            kind=kind,
            width=width,
            height=height,
            state=state,
            created_at=created_at,
            next_=next_,
            duration=duration,
        )


        imported_media.additional_properties = d
        return imported_media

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
