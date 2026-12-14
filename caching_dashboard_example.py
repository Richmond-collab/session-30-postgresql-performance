# tasks/views.py
from django.core.cache import cache
from django.shortcuts import render
from django.views.decorators.cache import cache_page

from .models import Task


def dashboard(request):
    stats = cache.get("dashboard_stats")
    if stats is None:  # cache miss: run the expensive queries once
        stats = {
            "total_tasks": Task.objects.count(),
            "completed": Task.objects.filter(completed=True).count(),
        }
        cache.set("dashboard_stats", stats, timeout=300)  # keep for 5 minutes
    return render(request, "dashboard.html", {"stats": stats})


# Alternative: cache the whole rendered page for 5 minutes
@cache_page(60 * 5)
def dashboard_cached(request):
    return render(request, "dashboard.html", {"total": Task.objects.count()})


# settings.py (example using Redis)
# CACHES = {
#     "default": {
#         "BACKEND": "django.core.cache.backends.redis.RedisCache",
#         "LOCATION": "redis://127.0.0.1:6379",
#     }
# }
