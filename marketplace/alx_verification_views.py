
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.views.decorators.cache import never_cache
from django.shortcuts import render
from django.core.mail import send_mail
from django.core.cache import cache
from django.conf import settings
from django.urls import reverse

from .alx_email_verification import (
    generate_verification_token,
    verify_email_token,
    is_email_verified,
)

@never_cache
@login_required(login_url="alx_account_login")
@require_http_methods(["GET", "POST"])
def request_verification(request):
    message = ""

    if is_email_verified(request.user):
        message = "Your email address is already verified."
    elif request.method == "POST":
        if not request.user.email:
            message = "Add an email address to your account first."
        elif not cache.add(
            f"alx_verify_{request.user.pk}", True, 60
        ):
            message = "Please wait before requesting another email."
        else:
            token = generate_verification_token(request.user)
            link = request.build_absolute_uri(
                reverse("alx_verify_email", args=[token])
            )

            try:
                sent = send_mail(
                    "Verify Your ALX Account",
                    f"Confirm your ALX email address: {link}",
                    settings.DEFAULT_FROM_EMAIL,
                    [request.user.email],
                    fail_silently=False
                )
                message = (
                    "Verification email sent."
                    if sent else "Email delivery unavailable."
                )
            except OSError:
                message = "Email delivery unavailable. Try again later."

    return render(request, "marketplace/email_verification.html", {
        "message": message,
        "heading": "Verify Your Email",
        "verified": is_email_verified(request.user),
    })

@never_cache
@login_required(login_url="alx_account_login")
@require_http_methods(["GET", "POST"])
def confirm_verification(request, token):
    confirmed = False
    message = "Confirm your email address below."

    if request.method == "POST":
        confirmed = verify_email_token(request.user, token)
        message = (
            "Your email has been successfully verified."
            if confirmed else "Invalid or expired verification link."
        )

    response = render(
        request, "marketplace/email_verification.html", {
            "message": message,
            "heading": "ALX Account Verification",
            "verified": confirmed,
            "confirm": True,
        }
    )
    response["Referrer-Policy"] = "no-referrer"
    return response
