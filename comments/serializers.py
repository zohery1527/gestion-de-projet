from .models import Comment
from rest_framework import serializers
from accounts.serializers import UserSerializer

class CommentSerializer(serializers.ModelSerializer):

    created_by_detaile= UserSerializer(source='created_by',read_only=True)
    
    class Meta:
        model=Comment
        fields=["id","message","task","user","created_by","created_by_detaile","created_at"]
