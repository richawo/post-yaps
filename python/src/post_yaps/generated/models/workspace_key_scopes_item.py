from enum import StrEnum

class WorkspaceKeyScopesItem(StrEnum):
    CHANNELSREAD = "channels:read"
    MEDIAREAD = "media:read"
    MEDIAWRITE = "media:write"
    POSTSREAD = "posts:read"
    POSTSSCHEDULE = "posts:schedule"
    POSTSWRITE = "posts:write"
    WEBHOOKSMANAGE = "webhooks:manage"

    def __str__(self) -> str:
        return str(self.value)
