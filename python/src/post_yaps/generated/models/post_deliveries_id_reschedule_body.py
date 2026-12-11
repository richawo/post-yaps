from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="PostDeliveriesIdRescheduleBody")



@_attrs_define
class PostDeliveriesIdRescheduleBody:
    """ 
        Attributes:
            scheduled_at (datetime.datetime):
            expected_scheduled_at (int):
     """

    scheduled_at: datetime.datetime
    expected_scheduled_at: int





    def to_dict(self) -> dict[str, Any]:
        scheduled_at = self.scheduled_at.isoformat()

        expected_scheduled_at = self.expected_scheduled_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "scheduledAt": scheduled_at,
            "expectedScheduledAt": expected_scheduled_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        scheduled_at = datetime.datetime.fromisoformat(d.pop("scheduledAt"))




        expected_scheduled_at = d.pop("expectedScheduledAt")

        post_deliveries_id_reschedule_body = cls(
            scheduled_at=scheduled_at,
            expected_scheduled_at=expected_scheduled_at,
        )

        return post_deliveries_id_reschedule_body

