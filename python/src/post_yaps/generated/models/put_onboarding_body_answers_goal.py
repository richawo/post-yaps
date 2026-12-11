from enum import StrEnum

class PutOnboardingBodyAnswersGoal(StrEnum):
    AUDIENCE = "audience"
    AUTOMATE = "automate"
    CONSISTENCY = "consistency"
    CUSTOMERS = "customers"
    TIME = "time"

    def __str__(self) -> str:
        return str(self.value)
