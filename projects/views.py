from django.shortcuts import render
from rest_framework import viewsets,filters,status
from .serializers import ProjectSerialize
from .models import Project
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticated
from .permissions import IsProjectCreatorOrReadOnly
from .permissions import IsProjectMemberOrSuperAdmin
from django.db import models
from rest_framework.decorators import action
from accounts.permissions import CanManageMembers
from rest_framework.response import Response
from accounts.models import User
from django.db.models import Q,Count


class ProjectViewSet(viewsets.ModelViewSet):

         
    serializer_class=ProjectSerialize
    filter_backends=[DjangoFilterBackend,filters.SearchFilter,filters.OrderingFilter]
    
    filterset_fields=['name','created_by']
    search_fields=['name','created_by']
    

    def get_queryset(self):
        user = self.request.user
        
        if user.is_superuser:
            return Project.objects.all()

        return Project.objects.filter(
            models.Q(created_by=user) | models.Q(membres=user)
        ).distinct()

    def perform_create(self, serializer):
        project=serializer.save(created_by=self.request.user)
        project.membres.add(self.request.user)
        
    def get_permissions(self):
        if self.action in ['update','partial_update','destroy']:
            return [IsAuthenticated(),IsProjectCreatorOrReadOnly()]
        return [IsAuthenticated(),IsProjectMemberOrSuperAdmin()]

    @action(detail=True, methods=['post'],permission_classes=[CanManageMembers()])
    def add_member(self,request,pk=None):
        
        project= self.get_object()
        user_id=request.data.get('user_id')
        
        if not user_id:
            return Response(
                {'error':'user_id est requis'},
                status=status.HTTP_400_BAD_REQUEST
                )
        try:
            user=User.objects.get(pk=user_id)
            
        except User.DoesNotExist:
            return Response(
                {'erreur':"utilisateur non trouve"},
                status=status.HTTP_404_NOT_FOUND
                )

        project.membres.add(user)
        
        return Response(
            {
                'message':f'{user.username} à été ajouter au projet {project.name}',
                'project':ProjectSerialize(project).data
            }
            )
    
    @action(detail=True,methods=['delete'],permission_classes=[CanManageMembers])
    def remove_member(self,request,pk=None):
        
        project= self.get_object()
        user_id=request.data.get('user_id')
        
        if not user_id:
            return Response(
                {'error':"user_id est requise"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user= User.objects.get(pk=user_id)
            
        except User.DoesNotExist:
            
            return Response(
                {'erreur':'Utilisateur non trouve'},
                status=status.HTTP_404_NOT_FOUND
            )
            
        project.membres.remove(user)
        
        return Response(
            {
                'message':f'{user.username} à été retire du  projet {project.name}',
                'project':ProjectSerialize(project).data
            }
        )
                
    @action(detail=True,methods=['get'])
    def stats(self,request,pk=None):
            
        project=self.get_object()
        tasks= project.tasks.all()
        total_tasks=tasks.count()
        
        if total_tasks==0:
            return Response({
                "project_name":project.name,
                "message":"Aucune tâche pour ce projet."
            })
        
        done_tasks=tasks.filter(status='done').count()
        todo_tasks=tasks.filter(status='todo').count()
        in_progress=tasks.filter(status='progress').count()
        
        progress_percentage=round((done_tasks/total_tasks)*100/2)
        
        return Response({
            "project_name":project.name,
            "total_tasks":total_tasks,
            "progress":f"{progress_percentage}%",
            "breakdown":{
                "done":done_tasks,
                "in_progress":in_progress,
                "todo":todo_tasks
            },
            "membres_count":project.membres.count()
        })