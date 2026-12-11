from enum import StrEnum

class PostWebhooksBodyEventsItem(StrEnum):
    ACCOUNT_CONNECTED = "account.connected"
    ACCOUNT_DISCONNECTED = "account.disconnected"
    DELIVERY_FAILED = "delivery.failed"
    DELIVERY_INBOX = "delivery.inbox"
    DELIVERY_NEEDS_REVIEW = "delivery.needs_review"
    DELIVERY_PUBLISHED = "delivery.published"

    def __str__(self) -> str:
        return str(self.value)
