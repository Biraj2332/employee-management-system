"""Role-based DRF permissions."""
from __future__ import annotations

from rest_framework.permissions import SAFE_METHODS, BasePermission


class Roles:
    ADMIN = "ADMIN"
    HR = "HR"
    MANAGER = "MANAGER"
    EMPLOYEE = "EMPLOYEE"

    CHOICES = [
        (ADMIN, "Admin"),
        (HR, "HR"),
        (MANAGER, "Manager"),
        (EMPLOYEE, "Employee"),
    ]


class HasRole(BasePermission):
    """Allow access only to users whose `role` is in `allowed_roles`."""

    allowed_roles: tuple[str, ...] = ()

    def has_permission(self, request, view) -> bool:
        user = request.user
        if not user or not user.is_authenticated:
            return False
        roles = getattr(view, "allowed_roles", None) or self.allowed_roles
        if not roles:
            return True
        return user.is_superuser or user.role in roles


def role_required(*roles: str):
    """Factory returning a `HasRole` subclass restricted to the given roles."""
    class _Perm(HasRole):
        allowed_roles = roles

    _Perm.__name__ = f"HasRole_{'_'.join(roles)}"
    return _Perm


IsAdmin = role_required(Roles.ADMIN)
IsAdminOrHR = role_required(Roles.ADMIN, Roles.HR)
IsAdminHRorManager = role_required(Roles.ADMIN, Roles.HR, Roles.MANAGER)


class IsOwnerOrPrivilegedRead(BasePermission):
    """Object-level: owners may read/write their record; ADMIN/HR may always; MANAGER read-only."""

    def has_object_permission(self, request, view, obj) -> bool:
        user = request.user
        if user.is_superuser or user.role in (Roles.ADMIN, Roles.HR):
            return True
        owner = getattr(obj, "user", None) or getattr(obj, "employee", None)
        owner_user = getattr(owner, "user", owner)
        if user.role == Roles.MANAGER and request.method in SAFE_METHODS:
            return True
        return owner_user == user
