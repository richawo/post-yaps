from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.account_feed_account import AccountFeedAccount
  from ..models.account_feed_posts_item import AccountFeedPostsItem





T = TypeVar("T", bound="AccountFeed")



@_attrs_define
class AccountFeed:
    """ 
        Attributes:
            account (AccountFeedAccount):
            posts (list[AccountFeedPostsItem]):
            next_cursor (None | str): Pass as cursor for the next page; null on the last page.
            note (str):
     """

    account: AccountFeedAccount
    posts: list[AccountFeedPostsItem]
    next_cursor: None | str
    note: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_feed_account import AccountFeedAccount # noqa: PLC0415
        from ..models.account_feed_posts_item import AccountFeedPostsItem # noqa: PLC0415
        account = self.account.to_dict()

        posts = []
        for posts_item_data in self.posts:
            posts_item = posts_item_data.to_dict()
            posts.append(posts_item)



        next_cursor: None | str
        next_cursor = self.next_cursor

        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "account": account,
            "posts": posts,
            "nextCursor": next_cursor,
            "note": note,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_feed_account import AccountFeedAccount # noqa: PLC0415
        from ..models.account_feed_posts_item import AccountFeedPostsItem # noqa: PLC0415
        d = dict(src_dict)
        account = AccountFeedAccount.from_dict(d.pop("account"))




        posts = []
        _posts = d.pop("posts")
        for posts_item_data in (_posts):
            posts_item = AccountFeedPostsItem.from_dict(posts_item_data)



            posts.append(posts_item)


        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor"))


        note = d.pop("note")

        account_feed = cls(
            account=account,
            posts=posts,
            next_cursor=next_cursor,
            note=note,
        )


        account_feed.additional_properties = d
        return account_feed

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
