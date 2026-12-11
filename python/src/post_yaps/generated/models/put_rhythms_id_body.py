from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.put_rhythms_id_body_slots_item import PutRhythmsIdBodySlotsItem





T = TypeVar("T", bound="PutRhythmsIdBody")



@_attrs_define
class PutRhythmsIdBody:
    """ 
        Attributes:
            revision (int):
            name (str):
            timezone (str):
            slots (list[PutRhythmsIdBodySlotsItem]):
            channel_ids (list[str] | Unset): Accounts these slots apply to. Omit or leave empty for every account. Add to
                queue only uses a rhythm that covers all of a post’s accounts.
     """

    revision: int
    name: str
    timezone: str
    slots: list[PutRhythmsIdBodySlotsItem]
    channel_ids: list[str] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.put_rhythms_id_body_slots_item import PutRhythmsIdBodySlotsItem # noqa: PLC0415
        revision = self.revision

        name = self.name

        timezone = self.timezone

        slots = []
        for slots_item_data in self.slots:
            slots_item = slots_item_data.to_dict()
            slots.append(slots_item)



        channel_ids: list[str] | Unset = UNSET
        if not isinstance(self.channel_ids, Unset):
            channel_ids = self.channel_ids




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "revision": revision,
            "name": name,
            "timezone": timezone,
            "slots": slots,
        })
        if channel_ids is not UNSET:
            field_dict["channelIds"] = channel_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.put_rhythms_id_body_slots_item import PutRhythmsIdBodySlotsItem # noqa: PLC0415
        d = dict(src_dict)
        revision = d.pop("revision")

        name = d.pop("name")

        timezone = d.pop("timezone")

        slots = []
        _slots = d.pop("slots")
        for slots_item_data in (_slots):
            slots_item = PutRhythmsIdBodySlotsItem.from_dict(slots_item_data)



            slots.append(slots_item)


        channel_ids = cast(list[str], d.pop("channelIds", UNSET))


        put_rhythms_id_body = cls(
            revision=revision,
            name=name,
            timezone=timezone,
            slots=slots,
            channel_ids=channel_ids,
        )

        return put_rhythms_id_body

