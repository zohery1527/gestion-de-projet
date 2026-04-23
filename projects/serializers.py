from rest_framework import serializers
from .models import Project
from accounts.serializers import UserSerializer


class ProjectSerialize(serializers.ModelSerializer):


    class Meta:
        model=Project
        fields=['id','name','description','created_by','membres','created_at']
        read_only_fields=['created_by']

    def to_representation(self,instance):

        representation=super().to_representation(instance)
        representation['created_by']=UserSerializer(instance.created_by).data
        representation['membres']=UserSerializer(instance.membres.all(),many=True).data
        return representation
