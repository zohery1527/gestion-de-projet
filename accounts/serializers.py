from rest_framework import serializers
from .models import User
from rest_framework.validators import UniqueValidator

class UserSerializer(serializers.ModelSerializer):
    
    email= serializers.EmailField(
        required=True,
        validators=[UniqueValidator(queryset=User.objects.all(),message="cette email est déjà utilisé.")]
    )
    
    
    password=serializers.CharField(write_only=True,required=True,style={'input_type':'password'})
    
    class Meta:
        model=User
        fields=["id","username","email","role","password","account_status"]
        extra_kwargs={
            'password':{'write_only':True}
        }

    def create(self, validated_data):
        
        user=User.objects.create_user(**validated_data)
        
        return user