# tasks/models.py
from django.db import models


class Task(models.Model):
    title = models.CharField(max_length=200, db_index=True)  # single-field index
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Composite index: speeds up queries filtering by both fields
        indexes = [
            models.Index(fields=["completed", "created_at"]),
        ]

    def __str__(self):
        return self.title
