from rest_framework import permissions


class IsStaffPermission(permissions.BasePermission):
    """Доступ разрешён только активным сотрудникам"""

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_staff)
