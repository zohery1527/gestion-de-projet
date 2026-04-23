from django.db import models
from django.conf import settings

User=settings.AUTH_USER_MODEL

class Project(models.Model):
    name=models.CharField(
        max_length=200,
        blank=True
        )
    description=models.TextField()
    created_by=models.ForeignKey(
        User,
        on_delete=models.CASCADE
        )
    membres=models.ManyToManyField(
        User,
        related_name="projects"
    )
    created_at=models.DateTimeField(
        auto_now_add=True
    )
    




