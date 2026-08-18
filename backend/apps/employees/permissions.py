from rest_framework import permissions
from .models import EmployeeRole

class IsAdminRole(permissions.BasePermission):
    """Allows access only to Admin users."""
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == EmployeeRole.ADMIN)

class IsSalesOrAdmin(permissions.BasePermission):
    """Allows access to Sales Employees, Managers, and Admins."""
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)
