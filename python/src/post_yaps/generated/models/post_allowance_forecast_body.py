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
  from ..models.post_allowance_forecast_body_targets_item import PostAllowanceForecastBodyTargetsItem





T = TypeVar("T", bound="PostAllowanceForecastBody")



@_attrs_define
class PostAllowanceForecastBody:
    """ 
        Attributes:
            post_ids (list[UUID] | Unset): Saved draft ids to schedule. Scheduled posts are already counted.
            channel_ids (list[str] | Unset): Accounts for a new post that uses caption.
            targets (list[PostAllowanceForecastBodyTargetsItem] | Unset):
            caption (str | Unset):
     """

    post_ids: list[UUID] | Unset = UNSET
    channel_ids: list[str] | Unset = UNSET
    targets: list[PostAllowanceForecastBodyTargetsItem] | Unset = UNSET
    caption: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_allowance_forecast_body_targets_item import PostAllowanceForecastBodyTargetsItem # noqa: PLC0415
        post_ids: list[str] | Unset = UNSET
        if not isinstance(self.post_ids, Unset):
            post_ids = []
            for post_ids_item_data in self.post_ids:
                post_ids_item = str(post_ids_item_data)
                post_ids.append(post_ids_item)



        channel_ids: list[str] | Unset = UNSET
        if not isinstance(self.channel_ids, Unset):
            channel_ids = self.channel_ids



        targets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.targets, Unset):
            targets = []
            for targets_item_data in self.targets:
                targets_item = targets_item_data.to_dict()
                targets.append(targets_item)



        caption = self.caption


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if post_ids is not UNSET:
            field_dict["postIds"] = post_ids
        if channel_ids is not UNSET:
            field_dict["channelIds"] = channel_ids
        if targets is not UNSET:
            field_dict["targets"] = targets
        if caption is not UNSET:
            field_dict["caption"] = caption

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_allowance_forecast_body_targets_item import PostAllowanceForecastBodyTargetsItem # noqa: PLC0415
        d = dict(src_dict)
        _post_ids = d.pop("postIds", UNSET)
        post_ids: list[UUID] | Unset = UNSET
        if _post_ids is not UNSET:
            post_ids = []
            for post_ids_item_data in _post_ids:
                post_ids_item = UUID(post_ids_item_data)



                post_ids.append(post_ids_item)


        channel_ids = cast(list[str], d.pop("channelIds", UNSET))


        _targets = d.pop("targets", UNSET)
        targets: list[PostAllowanceForecastBodyTargetsItem] | Unset = UNSET
        if _targets is not UNSET:
            targets = []
            for targets_item_data in _targets:
                targets_item = PostAllowanceForecastBodyTargetsItem.from_dict(targets_item_data)



                targets.append(targets_item)


        caption = d.pop("caption", UNSET)

        post_allowance_forecast_body = cls(
            post_ids=post_ids,
            channel_ids=channel_ids,
            targets=targets,
            caption=caption,
        )

        return post_allowance_forecast_body

