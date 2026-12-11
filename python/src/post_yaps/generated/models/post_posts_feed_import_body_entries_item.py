from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="PostPostsFeedImportBodyEntriesItem")



@_attrs_define
class PostPostsFeedImportBodyEntriesItem:
    """ 
        Attributes:
            identity (str): Original id:<RSS guid or Atom id>, or link:<normalized article URL> when there is no feed id.
            title (str):
            link (str): Exact HTTPS article URL, including its query and fragment. No URL is fetched.
     """

    identity: str
    title: str
    link: str





    def to_dict(self) -> dict[str, Any]:
        identity = self.identity

        title = self.title

        link = self.link


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "identity": identity,
            "title": title,
            "link": link,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        identity = d.pop("identity")

        title = d.pop("title")

        link = d.pop("link")

        post_posts_feed_import_body_entries_item = cls(
            identity=identity,
            title=title,
            link=link,
        )

        return post_posts_feed_import_body_entries_item

