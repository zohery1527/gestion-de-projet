from django.shortcuts import render
from rest_framework import viewsets,filters
from .serializers import ProjectSerialize
from .models import Project
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticated
from .permissions import IsProjectCreatorOrReadOnly
from .permissions import IsProjectMemberOrSuperAdmin
from django.db import models



class ProjectViewSet(viewsets.ModelViewSet):

         
    serializer_class=ProjectSerialize
    filter_backends=[DjangoFilterBackend,filters.SearchFilter,filters.OrderingFilter]
    
    filterset_fields=['name','created_by']
    search_fields=['name','created_by']
    

    # def get_queryset(self):
    #     return Project.objects.select_related('created_by').prefetch_related('membres').all()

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
