from django.db import transaction
from tasks.models import Task


def create_project_with_tasks(titles):
    """Either every task is created, or none are."""
    with transaction.atomic():
        for title in titles:
            Task.objects.create(title=title)
            if title == "":
                # Raising an error rolls back ALL tasks created above
                raise ValueError("Task title cannot be empty")
