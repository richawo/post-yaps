from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_posts_quick_batch_body_posts_item_overrides_item import PostPostsQuickBatchBodyPostsItemOverridesItem





T = TypeVar("T", bound="PostPostsQuickBatchBodyPostsItem")



@_attrs_define
class PostPostsQuickBatchBodyPostsItem:
    """ 
        Attributes:
            caption (str):
            channel_ids (list[str]):
            title (str | Unset):
            media_ids (list[str] | Unset):
            scheduled_at (None | str | Unset):
            timezone (str | Unset):
            overrides (list[PostPostsQuickBatchBodyPostsItemOverridesItem] | Unset):
     """

    caption: str
    channel_ids: list[str]
    title: str | Unset = UNSET
    media_ids: list[str] | Unset = UNSET
    scheduled_at: None | str | Unset = UNSET
    timezone: str | Unset = UNSET
    overrides: list[PostPostsQuickBatchBodyPostsItemOverridesItem] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_posts_quick_batch_body_posts_item_overrides_item import PostPostsQuickBatchBodyPostsItemOverridesItem # noqa: PLC0415
        caption = self.caption

        channel_ids = self.channel_ids



        title = self.title

        media_ids: list[str] | Unset = UNSET
        if not isinstance(self.media_ids, Unset):
            media_ids = self.media_ids



        scheduled_at: None | str | Unset
        if isinstance(self.scheduled_at, Unset):
            scheduled_at = UNSET
        else:
            scheduled_at = self.scheduled_at

        timezone = self.timezone

        overrides: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.overrides, Unset):
            overrides = []
            for overrides_item_data in self.overrides:
                overrides_item = overrides_item_data.to_dict()
                overrides.append(overrides_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "caption": caption,
            "channelIds": channel_ids,
        })
        if title is not UNSET:
            field_dict["title"] = title
        if media_ids is not UNSET:
            field_dict["mediaIds"] = media_ids
        if scheduled_at is not UNSET:
            field_dict["scheduledAt"] = scheduled_at
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if overrides is not UNSET:
            field_dict["overrides"] = overrides

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_posts_quick_batch_body_posts_item_overrides_item import PostPostsQuickBatchBodyPostsItemOverridesItem # noqa: PLC0415
        d = dict(src_dict)
        caption = d.pop("caption")

        channel_ids = cast(list[str], d.pop("channelIds"))


        title = d.pop("title", UNSET)

        media_ids = cast(list[str], d.pop("mediaIds", UNSET))


        def _parse_scheduled_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scheduled_at = _parse_scheduled_at(d.pop("scheduledAt", UNSET))


        timezone = d.pop("timezone", UNSET)

        _overrides = d.pop("overrides", UNSET)
        overrides: list[PostPostsQuickBatchBodyPostsItemOverridesItem] | Unset = UNSET
        if _overrides is not UNSET:
            overrides = []
            for overrides_item_data in _overrides:
                overrides_item = PostPostsQuickBatchBodyPostsItemOverridesItem.from_dict(overrides_item_data)



                overrides.append(overrides_item)


        post_posts_quick_batch_body_posts_item = cls(
            caption=caption,
            channel_ids=channel_ids,
            title=title,
            media_ids=media_ids,
            scheduled_at=scheduled_at,
            timezone=timezone,
            overrides=overrides,
        )

        return post_posts_quick_batch_body_posts_item

