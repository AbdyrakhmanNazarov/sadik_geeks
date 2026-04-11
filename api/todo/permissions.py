from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsOwnerOrAdmin(BasePermission):
    """
    Owner может управлять своими карточками
    Admin имеет полный доступ
    """

    def has_object_permission(self, request, view, obj):

        # ADMIN — полный доступ
        if request.user and request.user.is_staff:
            return True

        # OWNER — только свои объекты
        return obj.owner == request.user