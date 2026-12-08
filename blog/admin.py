from django.contrib import admin

from .models import Blog, Category, Comment, PageView


# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "enabled",
        "created_at",
        "updated_at",
    )
    search_fields = (
        "id",
        "name",
    )
    list_filter = (
        "created_at",
        "enabled",
    )
    list_editable = ("enabled",)


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}
    list_display = (
        "title",
        "category",
        "status",
        "is_featured",
        "created_at",
        "updated_at",
    )
    search_fields = (
        "id",
        "title",
        "slug",
        "category__name",
    )
    list_filter = (
        "category__name",
        "is_featured",
        "status",
        "created_at",
        "updated_at",
    )
    list_editable = (
        "status",
        "is_featured",
    )
    list_per_page = 25
    list_max_show_all = 200
    show_full_result_count = False


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        "blog__title",
        "user__username",
        "text",
        "hidden",
        "created_at",
        "updated_at",
    )
    search_fields = (
        "text",
        "blog__title",
    )
    list_filter = (
        "updated_at",
        "hidden",
        "user__username",
        "blog__title",
    )
    list_editable = ("hidden",)


@admin.register(PageView)
class PageViewAdmin(admin.ModelAdmin):
    list_display = (
        "path",
        "visitor_id",
        "get_visitor",
        "referrer",
        "viewed_at",
    )

    list_filter = ("viewed_at",)

    search_fields = (
        "path",
        "visitor_id",
        "user__username",
        "user__email",
        "referrer",
    )

    date_hierarchy = "viewed_at"

    ordering = ("-viewed_at",)

    list_per_page = 50

    readonly_fields = (
        "visitor_id",
        "user",
        "path",
        "referrer",
        "viewed_at",
    )

    @admin.display(description="Visitor", ordering="user__username")
    def get_visitor(self, obj):
        if obj.user:
            return f"{obj.user.username} (Registered)"

        return "Anonymous"
