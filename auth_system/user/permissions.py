from rest_framework.permissions import BasePermission
from rest_framework.exceptions import PermissionDenied


class IsAuthenticated(BasePermission):
    message = 'Требуется аутентификация'
    
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)


class IsAdmin(BasePermission):
    message = 'Требуются права администратора'
    
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        if not request.user.is_admin:
            raise PermissionDenied(self.message)
        
        return True
    

class HasPermission(BasePermission):
    message = 'У вас нет прав для выполнения этого действия'
    
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        permission_required = getattr(view, 'permission_required', None)
        
        if not permission_required:
            return True
        
        if request.user.is_admin:
            return True
        
        raise PermissionDenied(self.message)


class IsOwnerOrAdmin(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.id == obj.id:
            return True
        
        return request.user.is_admin
