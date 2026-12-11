from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.post_posts_plan_body_type_1_items_item import PostPostsPlanBodyType1ItemsItem





T = TypeVar("T", bound="PostPostsPlanBodyType1")



@_attrs_define
class PostPostsPlanBodyType1:
    """ 
        Attributes:
            clear_planned_dates (bool):
            items (list[PostPostsPlanBodyType1ItemsItem]):
     """

    clear_planned_dates: bool
    items: list[PostPostsPlanBodyType1ItemsItem]





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_posts_plan_body_type_1_items_item import PostPostsPlanBodyType1ItemsItem # noqa: PLC0415
        clear_planned_dates = self.clear_planned_dates

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "clearPlannedDates": clear_planned_dates,
            "items": items,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_posts_plan_body_type_1_items_item import PostPostsPlanBodyType1ItemsItem # noqa: PLC0415
        d = dict(src_dict)
        clear_planned_dates = d.pop("clearPlannedDates")

        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = PostPostsPlanBodyType1ItemsItem.from_dict(items_item_data)



            items.append(items_item)


        post_posts_plan_body_type_1 = cls(
            clear_planned_dates=clear_planned_dates,
            items=items,
        )

        return post_posts_plan_body_type_1

