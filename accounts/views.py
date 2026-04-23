from django.shortcuts import render
from rest_framework import viewsets,filters,status
from .models import User
from .serializers import UserSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import AllowAny,IsAuthenticated

from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken





class UserViewSet(viewsets.ModelViewSet):
    
    serializer_class=UserSerializer
    
    filter_backends=[DjangoFilterBackend,filters.SearchFilter,filters.OrderingFilter]
    filterset_fields=['role','account_status']
    search_fields=['username','email']
    ordering_fields=['username']
    ordering=['username']


    def get_permissions(self):
               
        if self.action == 'create':
            return [AllowAny()]
        return [IsAuthenticated()]
    

    def get_queryset(self):
        
        user=self.request.user
        
        if user.role =='admin' or user.is_superuser:
            return User.objects.all()
        
        return User.objects.filter(pk=user.pk)
    
    def create(self, request, *args, **kwargs):
        serializer=self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user=serializer.save()
        
        
        refresh=RefreshToken.for_user(user)
        
        headers= self.get_success_headers(serializer.data)
        
        return Response({
            "user":serializer.data,
            "tokens":{
                "refresh":str(refresh),
                "access":str(refresh.access_token),
            },
            "message":"Utilisateur créé avec succés. Bienvenue !"
        },status=status.HTTP_201_CREATED,headers=headers)
  
    
    

# Create your views here.
