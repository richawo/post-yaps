from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.put_onboarding_body_answers_cadence import PutOnboardingBodyAnswersCadence
from ..models.put_onboarding_body_answers_goal import PutOnboardingBodyAnswersGoal
from ..models.put_onboarding_body_answers_mode import PutOnboardingBodyAnswersMode
from ..models.put_onboarding_body_answers_who import PutOnboardingBodyAnswersWho
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.put_onboarding_body_answers_brand import PutOnboardingBodyAnswersBrand





T = TypeVar("T", bound="PutOnboardingBodyAnswers")



@_attrs_define
class PutOnboardingBodyAnswers:
    """ 
        Attributes:
            mode (PutOnboardingBodyAnswersMode | Unset):
            who (PutOnboardingBodyAnswersWho | Unset):
            goal (PutOnboardingBodyAnswersGoal | Unset):
            cadence (PutOnboardingBodyAnswersCadence | Unset):
            networks (list[str] | Unset):
            about (str | Unset):
            brand (PutOnboardingBodyAnswersBrand | Unset):
     """

    mode: PutOnboardingBodyAnswersMode | Unset = UNSET
    who: PutOnboardingBodyAnswersWho | Unset = UNSET
    goal: PutOnboardingBodyAnswersGoal | Unset = UNSET
    cadence: PutOnboardingBodyAnswersCadence | Unset = UNSET
    networks: list[str] | Unset = UNSET
    about: str | Unset = UNSET
    brand: PutOnboardingBodyAnswersBrand | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.put_onboarding_body_answers_brand import PutOnboardingBodyAnswersBrand # noqa: PLC0415
        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value


        who: str | Unset = UNSET
        if not isinstance(self.who, Unset):
            who = self.who.value


        goal: str | Unset = UNSET
        if not isinstance(self.goal, Unset):
            goal = self.goal.value


        cadence: str | Unset = UNSET
        if not isinstance(self.cadence, Unset):
            cadence = self.cadence.value


        networks: list[str] | Unset = UNSET
        if not isinstance(self.networks, Unset):
            networks = self.networks



        about = self.about

        brand: dict[str, Any] | Unset = UNSET
        if not isinstance(self.brand, Unset):
            brand = self.brand.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if mode is not UNSET:
            field_dict["mode"] = mode
        if who is not UNSET:
            field_dict["who"] = who
        if goal is not UNSET:
            field_dict["goal"] = goal
        if cadence is not UNSET:
            field_dict["cadence"] = cadence
        if networks is not UNSET:
            field_dict["networks"] = networks
        if about is not UNSET:
            field_dict["about"] = about
        if brand is not UNSET:
            field_dict["brand"] = brand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.put_onboarding_body_answers_brand import PutOnboardingBodyAnswersBrand # noqa: PLC0415
        d = dict(src_dict)
        _mode = d.pop("mode", UNSET)
        mode: PutOnboardingBodyAnswersMode | Unset
        if isinstance(_mode,  Unset):
            mode = UNSET
        else:
            mode = PutOnboardingBodyAnswersMode(_mode)




        _who = d.pop("who", UNSET)
        who: PutOnboardingBodyAnswersWho | Unset
        if isinstance(_who,  Unset):
            who = UNSET
        else:
            who = PutOnboardingBodyAnswersWho(_who)




        _goal = d.pop("goal", UNSET)
        goal: PutOnboardingBodyAnswersGoal | Unset
        if isinstance(_goal,  Unset):
            goal = UNSET
        else:
            goal = PutOnboardingBodyAnswersGoal(_goal)




        _cadence = d.pop("cadence", UNSET)
        cadence: PutOnboardingBodyAnswersCadence | Unset
        if isinstance(_cadence,  Unset):
            cadence = UNSET
        else:
            cadence = PutOnboardingBodyAnswersCadence(_cadence)




        networks = cast(list[str], d.pop("networks", UNSET))


        about = d.pop("about", UNSET)

        _brand = d.pop("brand", UNSET)
        brand: PutOnboardingBodyAnswersBrand | Unset
        if isinstance(_brand,  Unset):
            brand = UNSET
        else:
            brand = PutOnboardingBodyAnswersBrand.from_dict(_brand)




        put_onboarding_body_answers = cls(
            mode=mode,
            who=who,
            goal=goal,
            cadence=cadence,
            networks=networks,
            about=about,
            brand=brand,
        )

        return put_onboarding_body_answers

