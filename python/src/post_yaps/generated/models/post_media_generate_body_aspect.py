from enum import StrEnum

class PostMediaGenerateBodyAspect(StrEnum):
    PORTRAIT = "portrait"
    SQUARE = "square"
    STORY = "story"

    def __str__(self) -> str:
        return str(self.value)
