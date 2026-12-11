from enum import StrEnum

class PutOnboardingBodyAnswersMode(StrEnum):
    AGENT = "agent"
    APP = "app"
    BOTH = "both"

    def __str__(self) -> str:
        return str(self.value)
