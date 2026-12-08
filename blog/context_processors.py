from datetime import timedelta

from auditlog.models import LogEntry
from django.contrib.auth.models import User
from django.db.models import Count
from django.db.models.functions import TruncDate
from django.utils import timezone

from .models import Blog, Category, Comment, PageView


def get_categories(request):
    categories = Category.objects.filter(enabled=True)[:5]
    return {"nav_categories": categories}


def get_dashboard_home_data(request):
    now = timezone.now()
    today = now.date()
    start_date = today - timedelta(days=29)

    # Traffic today
    today_views = PageView.objects.filter(viewed_at__date=today)

    page_views_today = today_views.count()

    unique_visitors_today = today_views.values("visitor_id").distinct().count()

    # Authenticated and anonymous visitors today
    registered_visitors_today = (
        today_views.exclude(user__isnull=True).values("visitor_id").distinct().count()
    )

    anonymous_visitors_today = (
        today_views.filter(user__isnull=True).values("visitor_id").distinct().count()
    )

    # Daily traffic for the last 30 days
    daily_traffic = (
        PageView.objects.filter(
            viewed_at__date__gte=start_date,
            viewed_at__date__lte=today,
        )
        .annotate(date=TruncDate("viewed_at"))
        .values("date")
        .annotate(
            views=Count("id"),
            visitors=Count("visitor_id", distinct=True),
        )
        .order_by("date")
    )

    # Most visited pages
    top_pages = (
        PageView.objects.filter(
            viewed_at__date__gte=start_date,
            viewed_at__date__lte=today,
        )
        .values("path")
        .annotate(views=Count("id"))
        .order_by("-views")[:10]
    )

    return {
        "widgets": {
            # Existing widgets
            "categories": Category.objects.count(),
            "blogs": Blog.objects.count(),
            "users": User.objects.count(),
            "log_entries": LogEntry.objects.count(),
            "comments": Comment.objects.count(),
            # Traffic widgets
            "page_views_today": page_views_today,
            "unique_visitors_today": unique_visitors_today,
            "registered_visitors_today": registered_visitors_today,
            "anonymous_visitors_today": anonymous_visitors_today,
            "daily_traffic": list(daily_traffic),
            "top_pages": list(top_pages),
        }
    }
