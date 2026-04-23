from django.db import models
from django.conf import settings
from projects.models import Project

User=settings.AUTH_USER_MODEL

class Task(models.Model):
    STATUS_CHOISE=(
        ('todo','To Do'),
        ('progress','In Progress'),
        ('done','Done')
    )

    title=models.CharField(max_length=60,blank=True)
    description=models.TextField()
    project=models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="tasks"
        )
    assigned_to=models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True
    )
    status=models.CharField(
        max_length=20,
        choices=STATUS_CHOISE,
        default="todo" 
    )
    created_at=models.DateTimeField(
        auto_now_add=True
    )







# Create your models here.
