from django.contrib import admin

from .models import Blog, Category, Comment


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
