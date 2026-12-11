from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_posts_feed_import_body_entries_item import PostPostsFeedImportBodyEntriesItem
  from ..models.post_posts_feed_import_body_queue import PostPostsFeedImportBodyQueue
  from ..models.post_posts_feed_import_body_rhythm import PostPostsFeedImportBodyRhythm





T = TypeVar("T", bound="PostPostsFeedImportBody")



@_attrs_define
class PostPostsFeedImportBody:
    """ 
        Attributes:
            entries (list[PostPostsFeedImportBodyEntriesItem]):
            timezone (str):
            queue (PostPostsFeedImportBodyQueue | Unset):
            rhythm (PostPostsFeedImportBodyRhythm | Unset):
     """

    entries: list[PostPostsFeedImportBodyEntriesItem]
    timezone: str
    queue: PostPostsFeedImportBodyQueue | Unset = UNSET
    rhythm: PostPostsFeedImportBodyRhythm | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_posts_feed_import_body_entries_item import PostPostsFeedImportBodyEntriesItem # noqa: PLC0415
        from ..models.post_posts_feed_import_body_queue import PostPostsFeedImportBodyQueue # noqa: PLC0415
        from ..models.post_posts_feed_import_body_rhythm import PostPostsFeedImportBodyRhythm # noqa: PLC0415
        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)



        timezone = self.timezone

        queue: dict[str, Any] | Unset = UNSET
        if not isinstance(self.queue, Unset):
            queue = self.queue.to_dict()

        rhythm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rhythm, Unset):
            rhythm = self.rhythm.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "entries": entries,
            "timezone": timezone,
        })
        if queue is not UNSET:
            field_dict["queue"] = queue
        if rhythm is not UNSET:
            field_dict["rhythm"] = rhythm

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_posts_feed_import_body_entries_item import PostPostsFeedImportBodyEntriesItem # noqa: PLC0415
        from ..models.post_posts_feed_import_body_queue import PostPostsFeedImportBodyQueue # noqa: PLC0415
        from ..models.post_posts_feed_import_body_rhythm import PostPostsFeedImportBodyRhythm # noqa: PLC0415
        d = dict(src_dict)
        entries = []
        _entries = d.pop("entries")
        for entries_item_data in (_entries):
            entries_item = PostPostsFeedImportBodyEntriesItem.from_dict(entries_item_data)



            entries.append(entries_item)


        timezone = d.pop("timezone")

        _queue = d.pop("queue", UNSET)
        queue: PostPostsFeedImportBodyQueue | Unset
        if isinstance(_queue,  Unset):
            queue = UNSET
        else:
            queue = PostPostsFeedImportBodyQueue.from_dict(_queue)




        _rhythm = d.pop("rhythm", UNSET)
        rhythm: PostPostsFeedImportBodyRhythm | Unset
        if isinstance(_rhythm,  Unset):
            rhythm = UNSET
        else:
            rhythm = PostPostsFeedImportBodyRhythm.from_dict(_rhythm)




        post_posts_feed_import_body = cls(
            entries=entries,
            timezone=timezone,
            queue=queue,
            rhythm=rhythm,
        )

        return post_posts_feed_import_body

