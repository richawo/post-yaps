from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.post_posts_import_body_posts_item_targets_item import PostPostsImportBodyPostsItemTargetsItem





T = TypeVar("T", bound="PostPostsImportBodyPostsItem")



@_attrs_define
class PostPostsImportBodyPostsItem:
    """ 
        Attributes:
            title (str):
            caption (str):
            timezone (str):
            scheduled_at (None | str):
            media_ids (list[UUID]):
            targets (list[PostPostsImportBodyPostsItemTargetsItem]):
            stagger_minutes (int | Unset): Minutes between each account’s delivery when posting to several accounts (0 to
                120). The first account publishes at scheduledAt.
     """

    title: str
    caption: str
    timezone: str
    scheduled_at: None | str
    media_ids: list[UUID]
    targets: list[PostPostsImportBodyPostsItemTargetsItem]
    stagger_minutes: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_posts_import_body_posts_item_targets_item import PostPostsImportBodyPostsItemTargetsItem # noqa: PLC0415
        title = self.title

        caption = self.caption

        timezone = self.timezone

        scheduled_at: None | str
        scheduled_at = self.scheduled_at

        media_ids = []
        for media_ids_item_data in self.media_ids:
            media_ids_item = str(media_ids_item_data)
            media_ids.append(media_ids_item)



        targets = []
        for targets_item_data in self.targets:
            targets_item = targets_item_data.to_dict()
            targets.append(targets_item)



        stagger_minutes = self.stagger_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "title": title,
            "caption": caption,
            "timezone": timezone,
            "scheduledAt": scheduled_at,
            "mediaIds": media_ids,
            "targets": targets,
        })
        if stagger_minutes is not UNSET:
            field_dict["staggerMinutes"] = stagger_minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_posts_import_body_posts_item_targets_item import PostPostsImportBodyPostsItemTargetsItem # noqa: PLC0415
        d = dict(src_dict)
        title = d.pop("title")

        caption = d.pop("caption")

        timezone = d.pop("timezone")

        def _parse_scheduled_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        scheduled_at = _parse_scheduled_at(d.pop("scheduledAt"))


        media_ids = []
        _media_ids = d.pop("mediaIds")
        for media_ids_item_data in (_media_ids):
            media_ids_item = UUID(media_ids_item_data)



            media_ids.append(media_ids_item)


        targets = []
        _targets = d.pop("targets")
        for targets_item_data in (_targets):
            targets_item = PostPostsImportBodyPostsItemTargetsItem.from_dict(targets_item_data)



            targets.append(targets_item)


        stagger_minutes = d.pop("staggerMinutes", UNSET)

        post_posts_import_body_posts_item = cls(
            title=title,
            caption=caption,
            timezone=timezone,
            scheduled_at=scheduled_at,
            media_ids=media_ids,
            targets=targets,
            stagger_minutes=stagger_minutes,
        )

        return post_posts_import_body_posts_item

