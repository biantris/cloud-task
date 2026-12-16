import uuid

from django.db import models


class Task(models.Model):
    class Stage(models.TextChoices):
        TODO = "todo"
        DOING = "doing"
        DONE = "done"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    stage = models.CharField(max_length=5, choices=Stage.choices, default=Stage.TODO)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at", "id"]
