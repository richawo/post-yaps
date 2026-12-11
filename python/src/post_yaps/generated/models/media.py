from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.media_kind import MediaKind
from typing import cast
from typing import Literal, cast






T = TypeVar("T", bound="Media")



@_attrs_define
class Media:
    """ 
        Attributes:
            id (str):
            name (str):
            mime (str):
            bytes_ (int):
            kind (MediaKind):
            width (int | None):
            height (int | None):
            duration (float | None): Video length in seconds.
            state (Literal['ready']):
            created_at (int):
            trashed_at (int | None):
            purge_after (int | None):
            purging (int | None): 1 once permanent deletion has started; null outside trash.
     """

    id: str
    name: str
    mime: str
    bytes_: int
    kind: MediaKind
    width: int | None
    height: int | None
    duration: float | None
    state: Literal['ready']
    created_at: int
    trashed_at: int | None
    purge_after: int | None
    purging: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        mime = self.mime

        bytes_ = self.bytes_

        kind = self.kind.value

        width: int | None
        width = self.width

        height: int | None
        height = self.height

        duration: float | None
        duration = self.duration

        state = self.state

        created_at = self.created_at

        trashed_at: int | None
        trashed_at = self.trashed_at

        purge_after: int | None
        purge_after = self.purge_after

        purging: int | None
        purging = self.purging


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
            "duration": duration,
            "state": state,
            "createdAt": created_at,
            "trashedAt": trashed_at,
            "purgeAfter": purge_after,
            "purging": purging,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        mime = d.pop("mime")

        bytes_ = d.pop("bytes")

        kind = MediaKind(d.pop("kind"))




        def _parse_width(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        width = _parse_width(d.pop("width"))


        def _parse_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        height = _parse_height(d.pop("height"))


        def _parse_duration(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration = _parse_duration(d.pop("duration"))


        state = cast(Literal['ready'] , d.pop("state"))
        if state != 'ready':
            raise ValueError(f"state must match const 'ready', got '{state}'")

        created_at = d.pop("createdAt")

        def _parse_trashed_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        trashed_at = _parse_trashed_at(d.pop("trashedAt"))


        def _parse_purge_after(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        purge_after = _parse_purge_after(d.pop("purgeAfter"))


        def _parse_purging(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        purging = _parse_purging(d.pop("purging"))


        media = cls(
            id=id,
            name=name,
            mime=mime,
            bytes_=bytes_,
            kind=kind,
            width=width,
            height=height,
            duration=duration,
            state=state,
            created_at=created_at,
            trashed_at=trashed_at,
            purge_after=purge_after,
            purging=purging,
        )


        media.additional_properties = d
        return media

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
