from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.post_posts_quick_batch_body_posts_item import PostPostsQuickBatchBodyPostsItem





T = TypeVar("T", bound="PostPostsQuickBatchBody")



@_attrs_define
class PostPostsQuickBatchBody:
    """ 
        Attributes:
            posts (list[PostPostsQuickBatchBodyPostsItem]):
     """

    posts: list[PostPostsQuickBatchBodyPostsItem]





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_posts_quick_batch_body_posts_item import PostPostsQuickBatchBodyPostsItem # noqa: PLC0415
        posts = []
        for posts_item_data in self.posts:
            posts_item = posts_item_data.to_dict()
            posts.append(posts_item)




        field_dict: dict[str, Any] = {}

        field_dict.update({
            "posts": posts,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_posts_quick_batch_body_posts_item import PostPostsQuickBatchBodyPostsItem # noqa: PLC0415
        d = dict(src_dict)
        posts = []
        _posts = d.pop("posts")
        for posts_item_data in (_posts):
            posts_item = PostPostsQuickBatchBodyPostsItem.from_dict(posts_item_data)



            posts.append(posts_item)


        post_posts_quick_batch_body = cls(
            posts=posts,
        )

        return post_posts_quick_batch_body

