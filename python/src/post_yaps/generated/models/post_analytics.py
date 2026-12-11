from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_analytics_state import PostAnalyticsState
from typing import cast

if TYPE_CHECKING:
  from ..models.post_analytics_deliveries_item import PostAnalyticsDeliveriesItem





T = TypeVar("T", bound="PostAnalytics")



@_attrs_define
class PostAnalytics:
    """ 
        Attributes:
            post_id (str):
            title (str):
            state (PostAnalyticsState):
            deliveries (list[PostAnalyticsDeliveriesItem]):
            note (str):
     """

    post_id: str
    title: str
    state: PostAnalyticsState
    deliveries: list[PostAnalyticsDeliveriesItem]
    note: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_analytics_deliveries_item import PostAnalyticsDeliveriesItem # noqa: PLC0415
        post_id = self.post_id

        title = self.title

        state = self.state.value

        deliveries = []
        for deliveries_item_data in self.deliveries:
            deliveries_item = deliveries_item_data.to_dict()
            deliveries.append(deliveries_item)



        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "postId": post_id,
            "title": title,
            "state": state,
            "deliveries": deliveries,
            "note": note,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_analytics_deliveries_item import PostAnalyticsDeliveriesItem # noqa: PLC0415
        d = dict(src_dict)
        post_id = d.pop("postId")

        title = d.pop("title")

        state = PostAnalyticsState(d.pop("state"))




        deliveries = []
        _deliveries = d.pop("deliveries")
        for deliveries_item_data in (_deliveries):
            deliveries_item = PostAnalyticsDeliveriesItem.from_dict(deliveries_item_data)



            deliveries.append(deliveries_item)


        note = d.pop("note")

        post_analytics = cls(
            post_id=post_id,
            title=title,
            state=state,
            deliveries=deliveries,
            note=note,
        )


        post_analytics.additional_properties = d
        return post_analytics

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
