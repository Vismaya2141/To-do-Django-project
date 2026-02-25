from django.db import models
from django.utils import timezone


class Task(models.Model):
    """Task model for the to-do app."""
    title = models.CharField(max_length=200, help_text="Enter task title")
    description = models.TextField(blank=True, help_text="Enter task description")
    completed = models.BooleanField(default=False)
    created_date = models.DateTimeField(default=timezone.now)
    due_date = models.DateTimeField(blank=True, null=True, help_text="Optional due date")

    class Meta:
        ordering = ['-created_date']

    def __str__(self):
        return self.title
