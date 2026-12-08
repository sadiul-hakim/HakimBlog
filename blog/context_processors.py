from auditlog.models import LogEntry
from django.contrib.auth.models import User

from .models import Blog, Category, Comment


def get_categories(request):
    categories = Category.objects.filter(enabled=True)
    return {"categories": categories}


def get_dashboard_home_data(request):
    return {
        "widgets": {
            "categories": Category.objects.count(),
            "blogs": Blog.objects.count(),
            "users": User.objects.count(),
            "log_entries": LogEntry.objects.count(),
            "comments": Comment.objects.count(),
        }
    }
