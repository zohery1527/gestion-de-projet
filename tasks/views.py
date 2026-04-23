from django.shortcuts import render
from .serializers import TaskSerializer
from .models import Task
from rest_framework import viewsets,filters,status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticated
from .permissions import CanCreateTaskInProject,CanModifyTask,IsTaskProjectMemberOrSuperAdmin
from django.db import models
from rest_framework.decorators import action
from rest_framework.response import Response








class TaskViewSet(viewsets.ModelViewSet):
    serializer_class=TaskSerializer 
    filter_backends=[DjangoFilterBackend,filters.SearchFilter,filters.OrderingFilter]

    filterset_fields=['project','status','assigned_to']

    search_fields=['title','description']

    def get_queryset(self):
        
        user= self.request.user
        
        if user.is_superuser:
            return Task.objects.all()
       
        return Task.objects.filter(
            models.Q(project__created_by=user)| models.Q(project__membres=user)
        ).distinct() 
       
    def get_permissions(self):
        perms=[IsAuthenticated(),IsTaskProjectMemberOrSuperAdmin()]
        if self.action == 'create':
            perms.append(CanCreateTaskInProject()) 
            
        elif self.action in ['update','partial_update','destroy']:   
            perms.append(CanModifyTask())
            
                
        return perms


    @action(detail=True,methods=['post'])
    def complete(self,request,pk=None):
    
        task=self.get_object()
        
        if task.status == 'done':
            return Response(
                {'error':'Cette tâche est déjàt termine'},
                status=status.HTTP_400_BAD_REQUEST
                )
            
            
        task.status='done'
        task.save()
        
        serializer=self.get_serializer(task)
        
        return Response({
                'message':f'Tâche "{task.title}" marquée comme tremine',
                'task':serializer.data
            })
    
 
        
        
         



# Create your views here.
