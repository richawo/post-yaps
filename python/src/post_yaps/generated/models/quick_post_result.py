from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.issue import Issue
  from ..models.post import Post





T = TypeVar("T", bound="QuickPostResult")



@_attrs_define
class QuickPostResult:
    """ 
        Attributes:
            post (Post):
            issues (list[Issue]): Empty when the draft can be scheduled.
            next_steps (list[str]):
     """

    post: Post
    issues: list[Issue]
    next_steps: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.issue import Issue # noqa: PLC0415
        from ..models.post import Post # noqa: PLC0415
        post = self.post.to_dict()

        issues = []
        for issues_item_data in self.issues:
            issues_item = issues_item_data.to_dict()
            issues.append(issues_item)



        next_steps = self.next_steps




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "post": post,
            "issues": issues,
            "nextSteps": next_steps,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.issue import Issue # noqa: PLC0415
        from ..models.post import Post # noqa: PLC0415
        d = dict(src_dict)
        post = Post.from_dict(d.pop("post"))




        issues = []
        _issues = d.pop("issues")
        for issues_item_data in (_issues):
            issues_item = Issue.from_dict(issues_item_data)



            issues.append(issues_item)


        next_steps = cast(list[str], d.pop("nextSteps"))


        quick_post_result = cls(
            post=post,
            issues=issues,
            next_steps=next_steps,
        )


        quick_post_result.additional_properties = d
        return quick_post_result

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
