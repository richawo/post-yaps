from enum import StrEnum

class PostCaptionsAssistBodyMode(StrEnum):
    DRAFT = "draft"
    REWRITE = "rewrite"
    SHORTEN = "shorten"

    def __str__(self) -> str:
        return str(self.value)
