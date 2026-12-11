from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_state import PostState
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_target import PostTarget





T = TypeVar("T", bound="Post")



@_attrs_define
class Post:
    """ 
        Attributes:
            id (str):
            revision (int): Send this back when you edit or schedule the post.
            state (PostState):
            title (str):
            caption (str):
            media_ids (list[str]):
            targets (list[PostTarget]):
            timezone (str):
            scheduled_at (None | str): ISO 8601 time in UTC, or null for an undated draft.
            created_at (int): Epoch milliseconds.
            updated_at (int): Epoch milliseconds.
            source_carousel_id (str | Unset):
            agent (str | Unset): Name of the integration key that created the post.
     """

    id: str
    revision: int
    state: PostState
    title: str
    caption: str
    media_ids: list[str]
    targets: list[PostTarget]
    timezone: str
    scheduled_at: None | str
    created_at: int
    updated_at: int
    source_carousel_id: str | Unset = UNSET
    agent: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_target import PostTarget # noqa: PLC0415
        id = self.id

        revision = self.revision

        state = self.state.value

        title = self.title

        caption = self.caption

        media_ids = self.media_ids



        targets = []
        for targets_item_data in self.targets:
            targets_item = targets_item_data.to_dict()
            targets.append(targets_item)



        timezone = self.timezone

        scheduled_at: None | str
        scheduled_at = self.scheduled_at

        created_at = self.created_at

        updated_at = self.updated_at

        source_carousel_id = self.source_carousel_id

        agent = self.agent


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "revision": revision,
            "state": state,
            "title": title,
            "caption": caption,
            "mediaIds": media_ids,
            "targets": targets,
            "timezone": timezone,
            "scheduledAt": scheduled_at,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if source_carousel_id is not UNSET:
            field_dict["sourceCarouselId"] = source_carousel_id
        if agent is not UNSET:
            field_dict["agent"] = agent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_target import PostTarget # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        revision = d.pop("revision")

        state = PostState(d.pop("state"))




        title = d.pop("title")

        caption = d.pop("caption")

        media_ids = cast(list[str], d.pop("mediaIds"))


        targets = []
        _targets = d.pop("targets")
        for targets_item_data in (_targets):
            targets_item = PostTarget.from_dict(targets_item_data)



            targets.append(targets_item)


        timezone = d.pop("timezone")

        def _parse_scheduled_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        scheduled_at = _parse_scheduled_at(d.pop("scheduledAt"))


        created_at = d.pop("createdAt")

        updated_at = d.pop("updatedAt")

        source_carousel_id = d.pop("sourceCarouselId", UNSET)

        agent = d.pop("agent", UNSET)

        post = cls(
            id=id,
            revision=revision,
            state=state,
            title=title,
            caption=caption,
            media_ids=media_ids,
            targets=targets,
            timezone=timezone,
            scheduled_at=scheduled_at,
            created_at=created_at,
            updated_at=updated_at,
            source_carousel_id=source_carousel_id,
            agent=agent,
        )


        post.additional_properties = d
        return post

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
