from rest_framework import permissions


class IsCommentProjectMemberOrSuperAdmin(permissions.BasePermission):
    
    def has_object_permission(self, request, view,obj):
        
        if request.user.is_superuser:
            return True
        
        project=obj.task.project
        return request.user == project.created_by or request.user in project.membres.all()