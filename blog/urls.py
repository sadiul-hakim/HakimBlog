from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("posts/", views.all_posts, name="all_posts"),
    path(
        "category/<int:category_id>/", views.posts_by_category, name="posts_by_category"
    ),
    path("search/", views.posts_by_search, name="posts_by_search"),
    path("post/<slug:slug>/", views.post, name="post"),
]
