from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_posts_quick_batch_body_posts_item_overrides_item_settings import PostPostsQuickBatchBodyPostsItemOverridesItemSettings





T = TypeVar("T", bound="PostPostsQuickBatchBodyPostsItemOverridesItem")



@_attrs_define
class PostPostsQuickBatchBodyPostsItemOverridesItem:
    """ 
        Attributes:
            channel_id (str):
            caption (str | Unset):
            settings (PostPostsQuickBatchBodyPostsItemOverridesItemSettings | Unset):
     """

    channel_id: str
    caption: str | Unset = UNSET
    settings: PostPostsQuickBatchBodyPostsItemOverridesItemSettings | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_posts_quick_batch_body_posts_item_overrides_item_settings import PostPostsQuickBatchBodyPostsItemOverridesItemSettings # noqa: PLC0415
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
        from ..models.post_posts_quick_batch_body_posts_item_overrides_item_settings import PostPostsQuickBatchBodyPostsItemOverridesItemSettings # noqa: PLC0415
        d = dict(src_dict)
        channel_id = d.pop("channelId")

        caption = d.pop("caption", UNSET)

        _settings = d.pop("settings", UNSET)
        settings: PostPostsQuickBatchBodyPostsItemOverridesItemSettings | Unset
        if isinstance(_settings,  Unset):
            settings = UNSET
        else:
            settings = PostPostsQuickBatchBodyPostsItemOverridesItemSettings.from_dict(_settings)




        post_posts_quick_batch_body_posts_item_overrides_item = cls(
            channel_id=channel_id,
            caption=caption,
            settings=settings,
        )

        return post_posts_quick_batch_body_posts_item_overrides_item

