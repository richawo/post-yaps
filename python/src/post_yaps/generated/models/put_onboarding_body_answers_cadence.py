from enum import StrEnum

class PutOnboardingBodyAnswersCadence(StrEnum):
    DAILY = "daily"
    MULTI = "multi"
    VOLUME = "volume"
    WEEKLY = "weekly"

    def __str__(self) -> str:
        return str(self.value)
