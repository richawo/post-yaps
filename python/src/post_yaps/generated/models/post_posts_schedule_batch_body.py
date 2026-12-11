from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.post_posts_schedule_batch_body_items_item import PostPostsScheduleBatchBodyItemsItem





T = TypeVar("T", bound="PostPostsScheduleBatchBody")



@_attrs_define
class PostPostsScheduleBatchBody:
    """ 
        Attributes:
            items (list[PostPostsScheduleBatchBodyItemsItem]):
     """

    items: list[PostPostsScheduleBatchBodyItemsItem]





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_posts_schedule_batch_body_items_item import PostPostsScheduleBatchBodyItemsItem # noqa: PLC0415
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "items": items,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_posts_schedule_batch_body_items_item import PostPostsScheduleBatchBodyItemsItem # noqa: PLC0415
        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = PostPostsScheduleBatchBodyItemsItem.from_dict(items_item_data)



            items.append(items_item)


        post_posts_schedule_batch_body = cls(
            items=items,
        )

        return post_posts_schedule_batch_body

