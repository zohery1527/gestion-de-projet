from django.db import models
from django.conf import settings
from tasks.models import Task


User=settings.AUTH_USER_MODEL

class Comment(models.Model):
    task=models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="comments"
    )
    user=models.ForeignKey(
        User,
        on_delete=models.CASCADE
        )
    message=models.TextField()
    created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='comments',null=True)
    created_at=models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"comment by{self.created_by} on {self.task}"










