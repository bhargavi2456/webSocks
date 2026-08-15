from app.permissions.permissions import Permission
from app.permissions.roles import PlatformRole


def test_platform_roles_are_defined() -> None:
    assert PlatformRole.USER.value == "USER"
    assert PlatformRole.ADMIN.value == "ADMIN"
    assert set(PlatformRole.values()) == {"USER", "ADMIN"}


def test_permission_registry_is_initialized() -> None:
    assert Permission.USER_READ_SELF.value == "user:read:self"
    assert Permission.ADMIN_USER_READ.value == "admin:user:read"
    assert "message:create" in Permission.values()
