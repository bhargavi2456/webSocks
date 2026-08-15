from typing import Any

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.permissions.roles import PlatformRole

security_scheme = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security_scheme),
) -> dict[str, Any]:
    """Placeholder dependency for the future authenticated identity.

    This does not perform real JWT validation yet, but provides a clear
    extension point for the authenticated-user layer once auth is implemented.
    """

    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required",
        )

    return {
        "id": 0,
        "username": "placeholder-user",
        "role": PlatformRole.USER.value,
    }


async def require_role(*allowed_roles: PlatformRole):
    """Placeholder dependency that enforces platform role checks later."""

    async def dependency(current_user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
        if current_user.get("role") not in {role.value for role in allowed_roles}:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient platform role",
            )
        return current_user

    return dependency
