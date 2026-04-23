from rest_framework import permissions
from projects.models import Project

class IsTaskProjectMemberOrSuperAdmin(permissions.BasePermission):
    
    def has_object_permission(self,request,view,obj):
        
        if request.user.is_superuser:
            return True
        
        project=obj.project
        return request.user == project.created_by or request.user in project.membres.all()
        
        

class CanCreateTaskInProject(permissions.BasePermission):
    
    def has_permission(self,request,view):
        
        if not request.user.is_authenticated:
            return False
        if view.action != 'create':
            return True
        
        project_id= request.data.get('project')
        
        if not project_id:
            return False
        
        try:
            project=Project.objects.get(pk=project_id)
        except Project.DoesNotExist:
            return False
        return project.created_by==request.user
    
    
class CanModifyTask(permissions.BasePermission):
    
    def has_object_permission(self,request,view,obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        user=request.user
        
        return obj.assigned_to==user or obj.project.created_by==user
        
