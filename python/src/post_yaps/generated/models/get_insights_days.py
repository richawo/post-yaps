from enum import IntEnum

class GetInsightsDays(IntEnum):
    VALUE_7 = 7
    VALUE_30 = 30
    VALUE_90 = 90
    VALUE_365 = 365
    VALUE_1825 = 1825

    def __str__(self) -> str:
        return str(self.value)
