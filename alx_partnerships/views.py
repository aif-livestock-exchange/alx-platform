from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .forms import PartnershipForm

@require_http_methods(["GET", "POST"])
def apply(request):
    form = PartnershipForm(request.POST if request.method == "POST" else None)

    if request.method == "POST" and form.is_valid():
        form.save()
        request.session["alx_partnership_submitted"] = True
        return redirect("alx_partnerships:thanks")

    return render(
        request, "alx_partnerships/apply.html", {"form": form}
    )

def thanks(request):
    if not request.session.pop("alx_partnership_submitted", False):
        return redirect("alx_partnerships:apply")

    return render(request, "alx_partnerships/apply.html", {"submitted": True})
