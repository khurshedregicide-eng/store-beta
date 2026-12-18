from rest_framework.permissions import BasePermission


class IsOwnerOrAdmin(BasePermission):
    """
    Разрешает доступ владельцу объекта или администратору.
    """

    def has_object_permission(self, request, view, obj):
        if request.user.is_staff:
            return True

        return obj.user == request.user


class IsAdminOrReadOnly(BasePermission):
    """
    Читать могут все.
    Изменять могут только администраторы.
    """

    def has_permission(self, request, view):
        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return True

        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )