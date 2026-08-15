from enum import Enum


class PlatformRole(str, Enum):
    """Platform-level roles for all users across the application."""

    USER = "USER"
    ADMIN = "ADMIN"

    @classmethod
    def values(cls) -> list[str]:
        return [member.value for member in cls]
