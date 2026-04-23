from rest_framework import permissions

class IsAccountOrReadOnly(permissions.BasePermission):
    
    def has_object_permission(self,request,view,obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        return obj==request.user
    
class IsSelfOrAdmin(permissions.BasePermission):
    
    def has_object_permission(self, request, view, obj):
        
        if request.user.role == 'admin' or request.user.is_superuser:
            return True
        
        return obj== request.user
    
class CanManageMembers(permissions.BasePermission):
    
    def has_object_permission(self, request, view, obj):
        return obj.created_by == request.user