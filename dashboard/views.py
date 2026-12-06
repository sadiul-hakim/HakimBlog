from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.shortcuts import render

from blog.models import Blog, Category
from core.utils import is_manager, is_manager_or_editor


# Create your views here.
@login_required(login_url="login")
@user_passes_test(is_manager_or_editor)
def dashboard(request):
    context = {
        "dashboard": {
            "categories": Category.objects.count(),
            "blogs": Blog.objects.count(),
            "users": User.objects.count() if is_manager(request.user) else None,
        },
        "categories": Category.objects.all(),
    }

    return render(request, "dashboard/dashboard.html", context)
