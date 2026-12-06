from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.shortcuts import render

from blog.models import Blog, Category


def manager_or_editor(user):
    return user.groups.filter(name__in=["Manager", "Editor"]).exists()


# Create your views here.
@login_required(login_url="login")
@user_passes_test(manager_or_editor)
def dashboard(request):
    category_count = Category.objects.all().count()
    blog_count = Blog.objects.all().count()
    user_count = User.objects.all().count()

    context = {
        "dashboard": {
            "categories": category_count,
            "blogs": blog_count,
            "users": user_count,
        }
    }

    return render(request, "dashboard/dashboard.html", context)
