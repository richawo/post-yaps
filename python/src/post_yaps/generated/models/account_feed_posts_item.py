from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.metrics import Metrics





T = TypeVar("T", bound="AccountFeedPostsItem")



@_attrs_define
class AccountFeedPostsItem:
    """ 
        Attributes:
            delivery_id (str):
            post_id (str):
            title (str):
            caption (str):
            media_ids (list[str]):
            scheduled_at (int):
            published_at (int | None):
            remote_id (None | str):
            remote_url (None | str):
            metrics (Metrics | None):
     """

    delivery_id: str
    post_id: str
    title: str
    caption: str
    media_ids: list[str]
    scheduled_at: int
    published_at: int | None
    remote_id: None | str
    remote_url: None | str
    metrics: Metrics | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metrics import Metrics # noqa: PLC0415
        delivery_id = self.delivery_id

        post_id = self.post_id

        title = self.title

        caption = self.caption

        media_ids = self.media_ids



        scheduled_at = self.scheduled_at

        published_at: int | None
        published_at = self.published_at

        remote_id: None | str
        remote_id = self.remote_id

        remote_url: None | str
        remote_url = self.remote_url

        metrics: dict[str, Any] | None
        if isinstance(self.metrics, Metrics):
            metrics = self.metrics.to_dict()
        else:
            metrics = self.metrics


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "deliveryId": delivery_id,
            "postId": post_id,
            "title": title,
            "caption": caption,
            "mediaIds": media_ids,
            "scheduledAt": scheduled_at,
            "publishedAt": published_at,
            "remoteId": remote_id,
            "remoteUrl": remote_url,
            "metrics": metrics,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metrics import Metrics # noqa: PLC0415
        d = dict(src_dict)
        delivery_id = d.pop("deliveryId")

        post_id = d.pop("postId")

        title = d.pop("title")

        caption = d.pop("caption")

        media_ids = cast(list[str], d.pop("mediaIds"))


        scheduled_at = d.pop("scheduledAt")

        def _parse_published_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        published_at = _parse_published_at(d.pop("publishedAt"))


        def _parse_remote_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        remote_id = _parse_remote_id(d.pop("remoteId"))


        def _parse_remote_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        remote_url = _parse_remote_url(d.pop("remoteUrl"))


        def _parse_metrics(data: object) -> Metrics | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metrics_type_0 = Metrics.from_dict(data)



                return metrics_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Metrics | None, data)

        metrics = _parse_metrics(d.pop("metrics"))


        account_feed_posts_item = cls(
            delivery_id=delivery_id,
            post_id=post_id,
            title=title,
            caption=caption,
            media_ids=media_ids,
            scheduled_at=scheduled_at,
            published_at=published_at,
            remote_id=remote_id,
            remote_url=remote_url,
            metrics=metrics,
        )


        account_feed_posts_item.additional_properties = d
        return account_feed_posts_item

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
