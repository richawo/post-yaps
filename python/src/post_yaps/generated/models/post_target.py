from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_target_settings import PostTargetSettings





T = TypeVar("T", bound="PostTarget")



@_attrs_define
class PostTarget:
    """ 
        Attributes:
            channel_id (str):
            provider (str):
            settings (PostTargetSettings):
            caption (str | Unset): Overrides the post caption on this account.
     """

    channel_id: str
    provider: str
    settings: PostTargetSettings
    caption: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_target_settings import PostTargetSettings # noqa: PLC0415
        channel_id = self.channel_id

        provider = self.provider

        settings = self.settings.to_dict()

        caption = self.caption


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "channelId": channel_id,
            "provider": provider,
            "settings": settings,
        })
        if caption is not UNSET:
            field_dict["caption"] = caption

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_target_settings import PostTargetSettings # noqa: PLC0415
        d = dict(src_dict)
        channel_id = d.pop("channelId")

        provider = d.pop("provider")

        settings = PostTargetSettings.from_dict(d.pop("settings"))




        caption = d.pop("caption", UNSET)

        post_target = cls(
            channel_id=channel_id,
            provider=provider,
            settings=settings,
            caption=caption,
        )


        post_target.additional_properties = d
        return post_target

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
