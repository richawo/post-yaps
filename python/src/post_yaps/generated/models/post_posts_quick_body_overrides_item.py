from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_posts_quick_body_overrides_item_settings import PostPostsQuickBodyOverridesItemSettings





T = TypeVar("T", bound="PostPostsQuickBodyOverridesItem")



@_attrs_define
class PostPostsQuickBodyOverridesItem:
    """ 
        Attributes:
            channel_id (str):
            caption (str | Unset):
            settings (PostPostsQuickBodyOverridesItemSettings | Unset):
     """

    channel_id: str
    caption: str | Unset = UNSET
    settings: PostPostsQuickBodyOverridesItemSettings | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_posts_quick_body_overrides_item_settings import PostPostsQuickBodyOverridesItemSettings # noqa: PLC0415
        channel_id = self.channel_id

        caption = self.caption

        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "channelId": channel_id,
        })
        if caption is not UNSET:
            field_dict["caption"] = caption
        if settings is not UNSET:
            field_dict["settings"] = settings

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_posts_quick_body_overrides_item_settings import PostPostsQuickBodyOverridesItemSettings # noqa: PLC0415
        d = dict(src_dict)
        channel_id = d.pop("channelId")

        caption = d.pop("caption", UNSET)

        _settings = d.pop("settings", UNSET)
        settings: PostPostsQuickBodyOverridesItemSettings | Unset
        if isinstance(_settings,  Unset):
            settings = UNSET
        else:
            settings = PostPostsQuickBodyOverridesItemSettings.from_dict(_settings)




        post_posts_quick_body_overrides_item = cls(
            channel_id=channel_id,
            caption=caption,
            settings=settings,
        )

        return post_posts_quick_body_overrides_item

