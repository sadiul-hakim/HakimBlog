from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .models import Blog, Category, Comment


def home(request):
    posts = Blog.objects.filter(is_featured=False, status=1).order_by("-updated_at")[
        :15
    ]
    featured_post = Blog.objects.filter(is_featured=True, status=1).order_by(
        "updated_at"
    )
    context = {"featured_post": featured_post, "posts": posts}
    return render(request, "home.html", context)


def categories_page(request):
    categories = Category.objects.filter(enabled=True)
    context = {"categories": categories}
    return render(request, "categories.html", context)


def all_posts(request):
    posts_list = Blog.objects.filter(status=1).order_by("-updated_at")

    paginator = Paginator(posts_list, 25)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "page_obj": page_obj,
        "posts": page_obj.object_list,
    }

    return render(request, "all_posts.html", context)


def posts_by_category(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    posts = Blog.objects.select_related("category").filter(
        status=1, category=category_id
    )
    context = {"posts": posts, "category": category}
    return render(request, "posts_by_category.html", context)


def posts_by_search(request):
    text = request.GET.get("text")
    posts = Blog.objects.select_related("category").filter(
        Q(title__icontains=text)
        | Q(short_description__icontains=text)
        | Q(blog_body__icontains=text),
        status=1,
    )
    context = {"posts": posts, "text": text}
    return render(request, "posts_by_search.html", context)


def post(request, slug):
    post = get_object_or_404(Blog.objects.select_related("category"), slug=slug)
    comments = Comment.objects.filter(blog=post, hidden=False).order_by("-created_at")
    related_posts = (
        Blog.objects.select_related("category")
        .exclude(pk=post.id)
        .filter(category=post.category, status=1)
        .order_by("-updated_at")[:5]
    )

    context = {"post": post, "related_posts": related_posts, "comments": comments}
    return render(request, "post.html", context)


@login_required
def comment(request):
    if request.method == "POST":
        text = request.POST.get("comment")
        slug = request.POST.get("slug")
        post = get_object_or_404(Blog, slug=slug)
        comment = Comment(user=request.user, blog=post, text=text)
        comment.save()
    return redirect("post", slug=slug)


@login_required
def delete_comment(request, id):
    comment = get_object_or_404(Comment.objects.select_related("blog", "user"), id=id)
    if comment.user == request.user:
        comment.delete()

    return redirect("post", slug=comment.blog.slug)
