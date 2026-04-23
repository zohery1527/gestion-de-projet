from django.shortcuts import render
from rest_framework import viewsets,filters
from .models import Comment
from .serializers import CommentSerializer
from django_filters.rest_framework import DjangoFilterBackend
from .permissions import IsCommentProjectMemberOrSuperAdmin
from rest_framework.permissions import IsAuthenticated
from django.db import models
from rest_framework.decorators import action
from rest_framework.response import Response




class CommentViewSet(viewsets.ModelViewSet):

    serializer_class=CommentSerializer

    filter_backends=[DjangoFilterBackend,filters.SearchFilter,filters.OrderingFilter]

    filterset_fields=['user','created_by']

    search_fields=['user','description']


    def perform_create(self, serializer):
        
        serializer.save(created_by=self.request.user)

    def get_permissions(self):
        return [IsAuthenticated(),IsCommentProjectMemberOrSuperAdmin()]
        
    def get_queryset(self):
        user=self.request.user

        if user.is_superuser:
            return Comment.objects.all()
        
        return Comment.objects.filter(
            models.Q(task__project__created_by=user) | models.Q(task__project__membres=user)
        ).distinct()
    
    @action(detail=False,methods=['get'],url_path='by-task/(?P<task_id>[^/.]+)')
    def by_task(self,request,task_id=None):
        
        comments=self.get_queryset().filter(task_id=task_id)
        serializer=self.get_serializer(comments,many=True)
        return Response(serializer.data)

















# Create your views here.
