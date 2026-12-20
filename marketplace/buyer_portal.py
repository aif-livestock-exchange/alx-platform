from django import forms
from django.shortcuts import render, redirect
from .models import BuyerRequest

class BuyerForm(forms.ModelForm):
    class Meta:
        model = BuyerRequest
        fields = ["name", "business", "phone", "location", "quantity", "min_weight", "max_weight", "budget_per_kg", "required_date"]
        widgets = {"required_date": forms.DateInput(attrs={"type": "date"})}
        labels = {
            "min_weight": "Minimum weight (kg)",
            "max_weight": "Maximum weight (kg)",
            "budget_per_kg": "Budget per kg (NGN)",
        }

    def clean(self):
        data = super().clean()
        for field in ("quantity", "min_weight", "max_weight", "budget_per_kg"):
            value = data.get(field)
            if value is not None and value <= 0:
                self.add_error(field, "Enter a value greater than zero.")
        low = data.get("min_weight")
        high = data.get("max_weight")
        if low is not None and high is not None and high < low:
            self.add_error("max_weight", "Maximum weight must not be below minimum weight.")
        return data

def buyer_request(request):
    form = BuyerForm(request.POST if request.method == "POST" else None)
    form.fields.pop("submitted_by", None)
    form.fields.pop("listing", None)
    form.fields.pop("status", None)
    if request.method == "POST" and form.is_valid():
        buyer = form.save(commit=False)
        buyer.status = "Pending"
        buyer.submitted_by = request.user if request.user.is_authenticated else None
        buyer.save()
        request.session["buyer_submitted"] = True
        return redirect("alx_buyer_request")
    return render(request, "marketplace/buyer.html", {
        "form": form,
        "submitted": request.session.pop("buyer_submitted", False)
    })
