import logging
import uuid

from django.db import DatabaseError

from .models import PageView

logger = logging.getLogger(__name__)


class TrafficTrackingMiddleware:
    COOKIE_NAME = "blog_visitor_id"

    EXCLUDED_PREFIXES = (
        "/dashboard/",
        "/static/",
        "/media/",
    )

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        visitor_id = request.COOKIES.get(self.COOKIE_NAME)
        set_visitor_cookie = False

        try:
            visitor_id = uuid.UUID(visitor_id)
        except (ValueError, TypeError, AttributeError):
            visitor_id = uuid.uuid4()
            set_visitor_cookie = True

        request.traffic_visitor_id = visitor_id

        response = self.get_response(request)

        # Inside your middleware
        if self.should_track(request):
            try:
                PageView.objects.create(
                    visitor_id=visitor_id,
                    user=(request.user if request.user.is_authenticated else None),
                    path=request.path[:500],
                    referrer=request.META.get("HTTP_REFERER", "")[:1000],
                )
            except DatabaseError:
                logger.exception("Failed to record page view")

        if set_visitor_cookie:
            response.set_cookie(
                self.COOKIE_NAME,
                str(visitor_id),
                max_age=60 * 60 * 24 * 365,
                httponly=True,
                samesite="Lax",
                secure=request.is_secure(),
            )

        return response

    def should_track(self, request):
        if request.method != "GET":
            return False

        if request.path.startswith(self.EXCLUDED_PREFIXES):
            return False

        if request.path in (
            "/favicon.ico",
            "/robots.txt",
            "/sitemap.xml",
            "/serviceworker.js",
        ):
            return False

        if request.path.startswith(
            (
                "/api/",
                "/__debug__/",
            )
        ):
            return False

        return not request.headers.get("Accept", "").startswith("application/json")
