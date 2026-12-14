from tasks.models import Task

# One database query for all three tasks (instead of three .save() calls)
Task.objects.bulk_create([
    Task(title="Write report", description="Finish weekly report", completed=False),
    Task(title="Review code", description="Review pull requests", completed=False),
    Task(title="Send emails", description="Reply to pending emails", completed=False),
])
