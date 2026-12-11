from enum import StrEnum

class GetPostsPostState(StrEnum):
    ALL = "all"
    ARCHIVED = "archived"
    DRAFT = "draft"

    def __str__(self) -> str:
        return str(self.value)
