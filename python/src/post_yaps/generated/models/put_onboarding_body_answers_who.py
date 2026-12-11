from enum import StrEnum

class PutOnboardingBodyAnswersWho(StrEnum):
    AGENCY = "agency"
    BUSINESS = "business"
    CREATOR = "creator"
    DEVELOPER = "developer"

    def __str__(self) -> str:
        return str(self.value)
