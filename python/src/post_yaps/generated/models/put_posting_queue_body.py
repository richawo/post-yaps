from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.put_posting_queue_body_items_item import PutPostingQueueBodyItemsItem
  from ..models.put_posting_queue_body_rhythm import PutPostingQueueBodyRhythm





T = TypeVar("T", bound="PutPostingQueueBody")



@_attrs_define
class PutPostingQueueBody:
    """ 
        Attributes:
            revision (int):
            rhythm (PutPostingQueueBodyRhythm):
            items (list[PutPostingQueueBodyItemsItem]):
     """

    revision: int
    rhythm: PutPostingQueueBodyRhythm
    items: list[PutPostingQueueBodyItemsItem]





    def to_dict(self) -> dict[str, Any]:
        from ..models.put_posting_queue_body_items_item import PutPostingQueueBodyItemsItem # noqa: PLC0415
        from ..models.put_posting_queue_body_rhythm import PutPostingQueueBodyRhythm # noqa: PLC0415
        revision = self.revision

        rhythm = self.rhythm.to_dict()

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "revision": revision,
            "rhythm": rhythm,
            "items": items,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.put_posting_queue_body_items_item import PutPostingQueueBodyItemsItem # noqa: PLC0415
        from ..models.put_posting_queue_body_rhythm import PutPostingQueueBodyRhythm # noqa: PLC0415
        d = dict(src_dict)
        revision = d.pop("revision")

        rhythm = PutPostingQueueBodyRhythm.from_dict(d.pop("rhythm"))




        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = PutPostingQueueBodyItemsItem.from_dict(items_item_data)



            items.append(items_item)


        put_posting_queue_body = cls(
            revision=revision,
            rhythm=rhythm,
            items=items,
        )

        return put_posting_queue_body

