from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PostAllowanceForecastBodyTargetsItem")



@_attrs_define
class PostAllowanceForecastBodyTargetsItem:
    """ 
        Attributes:
            channel_id (str):
            caption (str | Unset):
     """

    channel_id: str
    caption: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        channel_id = self.channel_id

        caption = self.caption


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "channelId": channel_id,
        })
        if caption is not UNSET:
            field_dict["caption"] = caption

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel_id = d.pop("channelId")

        caption = d.pop("caption", UNSET)

        post_allowance_forecast_body_targets_item = cls(
            channel_id=channel_id,
            caption=caption,
        )

        return post_allowance_forecast_body_targets_item

