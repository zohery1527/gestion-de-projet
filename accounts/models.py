from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    ROLE_CHOISES=(
        ('admin','Admin'),
        ('owner','Owner'),
        ('membre','Membre'),
    )

    STATUS_CHOISE=(
        ('pending','Pending'),
        ('active','Active'),
    )

    role=models.CharField(max_length=20,choices=ROLE_CHOISES,default='membre')
    account_status=models.CharField(max_length=20,choices=STATUS_CHOISE,default='peding')
    is_active=models.BooleanField(default=True)
 









# Create your models here.
