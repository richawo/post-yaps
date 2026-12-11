from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.put_onboarding_body_answers import PutOnboardingBodyAnswers





T = TypeVar("T", bound="PutOnboardingBody")



@_attrs_define
class PutOnboardingBody:
    """ 
        Attributes:
            answers (PutOnboardingBodyAnswers):
            complete (bool | Unset):
     """

    answers: PutOnboardingBodyAnswers
    complete: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.put_onboarding_body_answers import PutOnboardingBodyAnswers # noqa: PLC0415
        answers = self.answers.to_dict()

        complete = self.complete


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "answers": answers,
        })
        if complete is not UNSET:
            field_dict["complete"] = complete

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.put_onboarding_body_answers import PutOnboardingBodyAnswers # noqa: PLC0415
        d = dict(src_dict)
        answers = PutOnboardingBodyAnswers.from_dict(d.pop("answers"))




        complete = d.pop("complete", UNSET)

        put_onboarding_body = cls(
            answers=answers,
            complete=complete,
        )

        return put_onboarding_body

