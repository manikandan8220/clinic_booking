from rest_framework import permissions

class IsOwnerOrStaff(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if user.is_staff:
            return True
        if hasattr(obj, 'patient') and obj.patient == user:
            return True
        if hasattr(obj, 'doctor') and obj.doctor == user:
            if request.method in permissions.SAFE_METHODS:
                return True
            return True
        return False
