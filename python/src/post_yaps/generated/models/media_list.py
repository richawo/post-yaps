from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.media import Media
  from ..models.media_list_storage import MediaListStorage





T = TypeVar("T", bound="MediaList")



@_attrs_define
class MediaList:
    """ 
        Attributes:
            media (list[Media]):
            next_cursor (None | str):
            storage (MediaListStorage):
     """

    media: list[Media]
    next_cursor: None | str
    storage: MediaListStorage
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.media import Media # noqa: PLC0415
        from ..models.media_list_storage import MediaListStorage # noqa: PLC0415
        media = []
        for media_item_data in self.media:
            media_item = media_item_data.to_dict()
            media.append(media_item)



        next_cursor: None | str
        next_cursor = self.next_cursor

        storage = self.storage.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "media": media,
            "nextCursor": next_cursor,
            "storage": storage,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.media import Media # noqa: PLC0415
        from ..models.media_list_storage import MediaListStorage # noqa: PLC0415
        d = dict(src_dict)
        media = []
        _media = d.pop("media")
        for media_item_data in (_media):
            media_item = Media.from_dict(media_item_data)



            media.append(media_item)


        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor"))


        storage = MediaListStorage.from_dict(d.pop("storage"))




        media_list = cls(
            media=media,
            next_cursor=next_cursor,
            storage=storage,
        )


        media_list.additional_properties = d
        return media_list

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
