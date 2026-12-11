from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.put_onboarding_body_answers_brand_voice import PutOnboardingBodyAnswersBrandVoice
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PutOnboardingBodyAnswersBrand")



@_attrs_define
class PutOnboardingBodyAnswersBrand:
    """ 
        Attributes:
            name (str | Unset):
            website (str | Unset):
            description (str | Unset):
            colors (list[str] | Unset):
            voice (PutOnboardingBodyAnswersBrandVoice | Unset):
     """

    name: str | Unset = UNSET
    website: str | Unset = UNSET
    description: str | Unset = UNSET
    colors: list[str] | Unset = UNSET
    voice: PutOnboardingBodyAnswersBrandVoice | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        website = self.website

        description = self.description

        colors: list[str] | Unset = UNSET
        if not isinstance(self.colors, Unset):
            colors = self.colors



        voice: str | Unset = UNSET
        if not isinstance(self.voice, Unset):
            voice = self.voice.value



        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if website is not UNSET:
            field_dict["website"] = website
        if description is not UNSET:
            field_dict["description"] = description
        if colors is not UNSET:
            field_dict["colors"] = colors
        if voice is not UNSET:
            field_dict["voice"] = voice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        website = d.pop("website", UNSET)

        description = d.pop("description", UNSET)

        colors = cast(list[str], d.pop("colors", UNSET))


        _voice = d.pop("voice", UNSET)
        voice: PutOnboardingBodyAnswersBrandVoice | Unset
        if isinstance(_voice,  Unset):
            voice = UNSET
        else:
            voice = PutOnboardingBodyAnswersBrandVoice(_voice)




        put_onboarding_body_answers_brand = cls(
            name=name,
            website=website,
            description=description,
            colors=colors,
            voice=voice,
        )

        return put_onboarding_body_answers_brand

