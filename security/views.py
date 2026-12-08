from django.conf import settings
from django.contrib import auth, messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.core.cache import cache
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.encoding import force_bytes, force_str
from django.utils.html import strip_tags
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode

from .forms import RegistrationForm


# Create your views here.
def register(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()

            send_verification_email(request, user)

            messages.success(
                request,
                "We have sent a verification link to your email address. "
                "Please check your inbox to activate your account.",
            )
            return redirect("login")
    else:
        form = RegistrationForm()

    context = {"form": form}
    return render(request, "register.html", context)


def login(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = AuthenticationForm(request, request.POST)

        if form.is_valid():
            user = form.get_user()
            auth.login(request, user)
            return redirect("home")

        # Check whether the credentials belong to an inactive user.
        username = request.POST.get("username")
        password = request.POST.get("password")

        inactive_user = User.objects.filter(
            username=username,
            is_active=False,
        ).first()

        if inactive_user and inactive_user.check_password(password):
            form.errors.clear()
            messages.warning(
                request,
                "Your email is not verified yet. Please verify your mail first."
                "Please check your inbox for verification link or request a new one.",
            )

    else:
        form = AuthenticationForm()

    context = {"form": form}
    return render(request, "login.html", context)


def verify_email(request, uidb64, token):

    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)

    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        if not user.is_active:
            user.is_active = True
            user.save(update_fields=["is_active"])

            messages.success(
                request,
                "Your email has been verified successfully. You can now log in.",
            )
        else:
            messages.info(request, "Your email is already verified.")

        return redirect("login")

    messages.error(request, "Your verification link is invalid or has expired.")

    return redirect("register")


def send_verification_email(request, user):

    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)

    verification_url = request.build_absolute_uri(
        reverse(
            "verify_email",
            kwargs={
                "uidb64": uid,
                "token": token,
            },
        )
    )

    html_message = render_to_string(
        "emails/verify_email.html",
        {
            "user": user,
            "verification_url": verification_url,
        },
    )

    send_mail(
        subject="Verify your email address",
        message=strip_tags(html_message),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        html_message=html_message,
        fail_silently=False,
    )


def resend_verification(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        email = request.POST.get("email", "").strip()

        user = User.objects.filter(email__iexact=email).first()

        if user and not user.is_active:
            # Prevent repeated email requests within 60 seconds.
            cache_key = f"verification_resend:{user.pk}"

            if cache.add(cache_key, True, timeout=60):
                send_verification_email(request, user)

        messages.success(
            request,
            "If an unverified account exists with that email, "
            "a verification link will be sent. Please check your inbox.",
        )

        return redirect("resend_verification")

    return render(request, "resend_verification.html")
