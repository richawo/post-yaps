from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_posts_id_queue_body_rhythm import PostPostsIdQueueBodyRhythm





T = TypeVar("T", bound="PostPostsIdQueueBody")



@_attrs_define
class PostPostsIdQueueBody:
    """ 
        Attributes:
            revision (int):
            rhythm (PostPostsIdQueueBodyRhythm | Unset): A saved rhythm covering every account on the post. Omit for the
                default: the most specific active rhythm covering them, then the backlog rhythm.
            stagger_minutes (int | Unset): Minutes between each account’s delivery. Omit to keep the draft’s saved stagger.
     """

    revision: int
    rhythm: PostPostsIdQueueBodyRhythm | Unset = UNSET
    stagger_minutes: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_posts_id_queue_body_rhythm import PostPostsIdQueueBodyRhythm # noqa: PLC0415
        revision = self.revision

        rhythm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rhythm, Unset):
            rhythm = self.rhythm.to_dict()

        stagger_minutes = self.stagger_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "revision": revision,
        })
        if rhythm is not UNSET:
            field_dict["rhythm"] = rhythm
        if stagger_minutes is not UNSET:
            field_dict["staggerMinutes"] = stagger_minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_posts_id_queue_body_rhythm import PostPostsIdQueueBodyRhythm # noqa: PLC0415
        d = dict(src_dict)
        revision = d.pop("revision")

        _rhythm = d.pop("rhythm", UNSET)
        rhythm: PostPostsIdQueueBodyRhythm | Unset
        if isinstance(_rhythm,  Unset):
            rhythm = UNSET
        else:
            rhythm = PostPostsIdQueueBodyRhythm.from_dict(_rhythm)




        stagger_minutes = d.pop("staggerMinutes", UNSET)

        post_posts_id_queue_body = cls(
            revision=revision,
            rhythm=rhythm,
            stagger_minutes=stagger_minutes,
        )

        return post_posts_id_queue_body

