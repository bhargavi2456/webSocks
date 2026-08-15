"""Authorization primitives for platform roles and permissions."""

from .permissions import Permission
from .roles import PlatformRole

__all__ = ["PlatformRole", "Permission"]
