from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_posts_import_body_posts_item_targets_item_settings import PostPostsImportBodyPostsItemTargetsItemSettings





T = TypeVar("T", bound="PostPostsImportBodyPostsItemTargetsItem")



@_attrs_define
class PostPostsImportBodyPostsItemTargetsItem:
    """ 
        Attributes:
            channel_id (str):
            provider (str):
            settings (PostPostsImportBodyPostsItemTargetsItemSettings):
            caption (str | Unset):
     """

    channel_id: str
    provider: str
    settings: PostPostsImportBodyPostsItemTargetsItemSettings
    caption: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_posts_import_body_posts_item_targets_item_settings import PostPostsImportBodyPostsItemTargetsItemSettings # noqa: PLC0415
        channel_id = self.channel_id

        provider = self.provider

        settings = self.settings.to_dict()

        caption = self.caption


        field_dict: dict[str, Any] = {}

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
        from ..models.post_posts_import_body_posts_item_targets_item_settings import PostPostsImportBodyPostsItemTargetsItemSettings # noqa: PLC0415
        d = dict(src_dict)
        channel_id = d.pop("channelId")

        provider = d.pop("provider")

        settings = PostPostsImportBodyPostsItemTargetsItemSettings.from_dict(d.pop("settings"))




        caption = d.pop("caption", UNSET)

        post_posts_import_body_posts_item_targets_item = cls(
            channel_id=channel_id,
            provider=provider,
            settings=settings,
            caption=caption,
        )

        return post_posts_import_body_posts_item_targets_item

