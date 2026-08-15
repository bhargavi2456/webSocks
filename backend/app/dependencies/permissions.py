from typing import Any

from fastapi import Depends, HTTPException, status

from app.dependencies.auth import get_current_user


async def require_permission(*required_permissions: str):
    """Placeholder dependency for future permission checks.

    It is intentionally generic so the application can later validate both
    platform permissions and resource-specific authorization decisions.
    """

    async def dependency(current_user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
        _ = current_user
        if not required_permissions:
            return current_user

        available_permissions = set()
        if not available_permissions.issuperset(required_permissions):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied",
            )

        return current_user

    return dependency
