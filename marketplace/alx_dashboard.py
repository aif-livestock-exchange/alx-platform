
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from .alx_email_verification import is_email_verified

@never_cache
@login_required(login_url="alx_account_login")
def account_dashboard(request):
    return render(request, "marketplace/account_dashboard.html", {
        "verified": is_email_verified(request.user),
        "roles": request.user.groups.all(),
    })
