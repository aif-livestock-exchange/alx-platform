
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .models import LivestockListing, BuyerRequest, Farm

@require_http_methods(["GET", "POST"])
def signup(request):
    if request.user.is_authenticated:
        return redirect("alx_account_dashboard")

    form = UserCreationForm(
        request.POST if request.method == "POST" else None
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("alx_login")

    return render(request, "marketplace/account_access.html", {
        "form": form,
        "heading": "Create Your ALX Account",
        "signup": True
    })

@login_required(login_url="/account/login/")
def account_dashboard(request):
    farms = Farm.objects.filter(
        submitted_by=request.user
    ).order_by("-registered_at")

    listings = LivestockListing.objects.filter(
        submitted_by=request.user
    ).order_by("-created_at")

    enquiries = BuyerRequest.objects.filter(
        submitted_by=request.user
    ).order_by("-created_at")

    return render(request, "marketplace/account_dashboard.html", {
        "farms": farms,
        "listings": listings,
        "enquiries": enquiries
    })



from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.decorators.http import require_http_methods
from django.views.decorators.cache import never_cache

if not callable(globals().get("register_account")):

    class ALXFixedRegistrationForm(UserCreationForm):
        email = forms.EmailField(required=True)

        class Meta:
            model = get_user_model()
            fields = ("username", "email")

        def clean_email(self):
            email = self.cleaned_data["email"].strip()
            if get_user_model().objects.filter(email__iexact=email).exists():
                raise forms.ValidationError("Unable to register with this email.")
            return email

    @never_cache
    @require_http_methods(["GET", "POST"])
    def register_account(request):
        if request.user.is_authenticated:
            return redirect("alx_account_dashboard")

        form = ALXFixedRegistrationForm(request.POST or None)

        if request.method == "POST" and form.is_valid():
            form.save()
            return redirect("alx_account_login")

        return render(request, "marketplace/account_access.html", {
            "form": form,
            "heading": "Create Your ALX Account",
            "registration": True,
        })

if not callable(globals().get("ALXLoginView")):

    class ALXLoginView(LoginView):
        template_name = "marketplace/account_access.html"
        next_page = reverse_lazy("alx_account_dashboard")
        extra_context = {"heading": "Welcome to ALX"}
