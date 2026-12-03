
import pytest

from core.permissions import PermissionManager


def test_public_access():

    manager = PermissionManager()

    assert manager.check_permission(
        "PUBLIC",
        "PUBLIC"
    )


def test_admin_access():

    manager = PermissionManager()

    assert manager.check_permission(
        "ADMIN",
        "PUBLIC"
    )


def test_public_cannot_access_admin():

    manager = PermissionManager()

    with pytest.raises(PermissionError):

        manager.check_permission(
            "PUBLIC",
            "ADMIN"
        )


def test_authenticated_cannot_access_admin():

    manager = PermissionManager()

    with pytest.raises(PermissionError):

        manager.check_permission(
            "AUTHENTICATED",
            "ADMIN"
        )
