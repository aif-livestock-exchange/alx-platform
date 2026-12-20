from django import forms
from django.shortcuts import render, redirect
from .models import Farm

class FarmRegistrationForm(forms.ModelForm):
    class Meta:
        model = Farm
        fields = ["name", "owner", "phone", "state", "lga", "capacity", "pfan_member"]
        labels = {
            "name": "Farm Name",
            "owner": "Farm Representative",
            "phone": "Contact Number",
            "lga": "Local Government Area",
            "capacity": "Production Capacity",
            "pfan_member": "PFAN Membership (Self-reported)"
        }

def register_farm(request):
    form = FarmRegistrationForm(request.POST if request.method == "POST" else None)
    form.fields.pop("submitted_by", None)
    form.fields.pop("listing", None)
    form.fields.pop("status", None)
    if request.method == "POST" and form.is_valid():
        farm = form.save(commit=False)
        farm.status = "Pending"
        farm.submitted_by = request.user if request.user.is_authenticated else None
        farm.save()
        return redirect("/register-farm/?submitted=1")
    return render(request, "marketplace/register.html", {
        "form": form,
        "submitted": request.GET.get("submitted") == "1"
    })
