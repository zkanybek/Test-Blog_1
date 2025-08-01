from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Только владелец объекта может редактировать его.
    Остальные — только читать.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user
