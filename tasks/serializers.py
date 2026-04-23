from rest_framework import serializers
from .models import Task
from projects.serializers import ProjectSerialize
from accounts.serializers import UserSerializer


class TaskSerializer(serializers.ModelSerializer):


    project_detail=ProjectSerialize(source='project',read_only=True)
    assigned_to_detail=UserSerializer(source='user',read_only=True)


    class Meta:
        model=Task
        fields=['id','title','description','project',
                'assigned_to','status','created_at','project_detail','assigned_to_detail']
        
