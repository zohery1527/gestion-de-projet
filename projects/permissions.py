from rest_framework import permissions

class IsProjectCreatorOrReadOnly(permissions.BasePermission):
    
    def has_object_permission(self,request,view,obj):
        if request.method in permissions.SAFE_METHODS:
           return True
             
        return obj.created_by==request.user
    
class IsProjectMemberOrSuperAdmin(permissions.BasePermission):
    
    def has_object_permission(self,request,view,obj):
        if request.user.is_superuser:
            return True
        
        return obj.created_by==request.user or request.user in obj.membres.all()