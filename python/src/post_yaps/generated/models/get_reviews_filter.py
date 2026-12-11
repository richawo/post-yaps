from enum import StrEnum

class GetReviewsFilter(StrEnum):
    ALL = "all"
    APPROVED = "approved"
    CHANGES_REQUESTED = "changes_requested"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
