from enum import StrEnum

class GetPostsStatus(StrEnum):
    ALL = "all"
    ATTENTION = "attention"
    CANCELLED = "cancelled"
    FAILED = "failed"
    INBOX = "inbox"
    NEEDS_REVIEW = "needs_review"
    POLLING = "polling"
    PREPARING = "preparing"
    PUBLISHED = "published"
    SCHEDULED = "scheduled"
    SUBMITTING = "submitting"

    def __str__(self) -> str:
        return str(self.value)
