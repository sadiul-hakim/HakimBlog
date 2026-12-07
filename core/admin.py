from auditlog.admin import LogEntryAdmin as BaseLogEntryAdmin
from auditlog.models import LogEntry
from django.contrib import admin

from .models import NavigationLink, Setting

admin.site.register(Setting)


@admin.register(NavigationLink)
class NavigationLinkAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "url",
        "is_external",
        "enabled",
        "order",
    )

    list_editable = (
        "enabled",
        "order",
    )

    list_filter = (
        "enabled",
        "is_external",
    )

    search_fields = (
        "title",
        "url",
    )


admin.site.unregister(LogEntry)


@admin.register(LogEntry)
class LogEntryAdmin(BaseLogEntryAdmin):
    list_per_page = 20
    list_max_show_all = 200
    show_full_result_count = False

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser
