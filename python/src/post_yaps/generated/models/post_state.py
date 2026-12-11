from enum import StrEnum

class PostState(StrEnum):
    ARCHIVED = "archived"
    DRAFT = "draft"
    SCHEDULED = "scheduled"

    def __str__(self) -> str:
        return str(self.value)
