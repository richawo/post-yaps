from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_posts_plan_body_type_0_items_item import PostPostsPlanBodyType0ItemsItem
  from ..models.post_posts_plan_body_type_0_queue import PostPostsPlanBodyType0Queue
  from ..models.post_posts_plan_body_type_0_rhythm import PostPostsPlanBodyType0Rhythm





T = TypeVar("T", bound="PostPostsPlanBodyType0")



@_attrs_define
class PostPostsPlanBodyType0:
    """ 
        Attributes:
            timezone (str):
            items (list[PostPostsPlanBodyType0ItemsItem]):
            rhythm (PostPostsPlanBodyType0Rhythm | Unset):
            queue (PostPostsPlanBodyType0Queue | Unset):
     """

    timezone: str
    items: list[PostPostsPlanBodyType0ItemsItem]
    rhythm: PostPostsPlanBodyType0Rhythm | Unset = UNSET
    queue: PostPostsPlanBodyType0Queue | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_posts_plan_body_type_0_items_item import PostPostsPlanBodyType0ItemsItem # noqa: PLC0415
        from ..models.post_posts_plan_body_type_0_queue import PostPostsPlanBodyType0Queue # noqa: PLC0415
        from ..models.post_posts_plan_body_type_0_rhythm import PostPostsPlanBodyType0Rhythm # noqa: PLC0415
        timezone = self.timezone

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)



        rhythm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rhythm, Unset):
            rhythm = self.rhythm.to_dict()

        queue: dict[str, Any] | Unset = UNSET
        if not isinstance(self.queue, Unset):
            queue = self.queue.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "timezone": timezone,
            "items": items,
        })
        if rhythm is not UNSET:
            field_dict["rhythm"] = rhythm
        if queue is not UNSET:
            field_dict["queue"] = queue

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_posts_plan_body_type_0_items_item import PostPostsPlanBodyType0ItemsItem # noqa: PLC0415
        from ..models.post_posts_plan_body_type_0_queue import PostPostsPlanBodyType0Queue # noqa: PLC0415
        from ..models.post_posts_plan_body_type_0_rhythm import PostPostsPlanBodyType0Rhythm # noqa: PLC0415
        d = dict(src_dict)
        timezone = d.pop("timezone")

        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = PostPostsPlanBodyType0ItemsItem.from_dict(items_item_data)



            items.append(items_item)


        _rhythm = d.pop("rhythm", UNSET)
        rhythm: PostPostsPlanBodyType0Rhythm | Unset
        if isinstance(_rhythm,  Unset):
            rhythm = UNSET
        else:
            rhythm = PostPostsPlanBodyType0Rhythm.from_dict(_rhythm)




        _queue = d.pop("queue", UNSET)
        queue: PostPostsPlanBodyType0Queue | Unset
        if isinstance(_queue,  Unset):
            queue = UNSET
        else:
            queue = PostPostsPlanBodyType0Queue.from_dict(_queue)




        post_posts_plan_body_type_0 = cls(
            timezone=timezone,
            items=items,
            rhythm=rhythm,
            queue=queue,
        )

        return post_posts_plan_body_type_0

