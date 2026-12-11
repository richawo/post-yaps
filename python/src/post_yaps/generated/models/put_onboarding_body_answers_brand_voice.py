from enum import StrEnum

class PutOnboardingBodyAnswersBrandVoice(StrEnum):
    BOLD = "bold"
    EXPERT = "expert"
    PLAIN = "plain"
    PLAYFUL = "playful"
    WARM = "warm"

    def __str__(self) -> str:
        return str(self.value)
