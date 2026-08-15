from enum import Enum


class Permission(str, Enum):
    """Central permission registry for future RBAC enforcement.

    The application is intentionally thin here: it establishes the pattern
    for future permissions without introducing the full permission matrix yet.
    """

    USER_READ_SELF = "user:read:self"
    USER_UPDATE_SELF = "user:update:self"
    USER_DELETE_SELF = "user:delete:self"

    CONVERSATION_CREATE = "conversation:create"
    CONVERSATION_READ = "conversation:read"
    CONVERSATION_UPDATE = "conversation:update"
    CONVERSATION_DELETE = "conversation:delete"

    MESSAGE_CREATE = "message:create"
    MESSAGE_READ = "message:read"
    MESSAGE_UPDATE = "message:update"
    MESSAGE_DELETE = "message:delete"

    ADMIN_USER_READ = "admin:user:read"
    ADMIN_USER_UPDATE = "admin:user:update"
    ADMIN_USER_SUSPEND = "admin:user:suspend"
    ADMIN_USER_DELETE = "admin:user:delete"

    @classmethod
    def values(cls) -> list[str]:
        return [member.value for member in cls]
