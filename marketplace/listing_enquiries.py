
from datetime import date
from django import forms
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.template import engines
from django.views.decorators.http import require_http_methods
from .models import BuyerRequest, LivestockListing

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = BuyerRequest
        fields = [
            "name", "business", "phone", "location",
            "quantity", "min_weight", "max_weight",
            "budget_per_kg", "required_date"
        ]
        widgets = {
            "required_date": forms.DateInput(
                attrs={"type": "date"}
            )
        }

    def __init__(self, *args, listing, **kwargs):
        super().__init__(*args, **kwargs)
        self.listing = listing

    def clean(self):
        d = super().clean()

        quantity = d.get("quantity")
        low = d.get("min_weight")
        high = d.get("max_weight")
        budget = d.get("budget_per_kg")
        required = d.get("required_date")

        if quantity is not None and not 1 <= quantity <= self.listing.quantity:
            self.add_error("quantity", "Enter a valid available quantity.")

        if low is not None and low <= 0:
            self.add_error("min_weight", "Enter a positive weight.")

        if low is not None and high is not None and high < low:
            self.add_error("max_weight", "Maximum weight must not be below minimum weight.")

        if budget is not None and budget <= 0:
            self.add_error("budget_per_kg", "Enter a positive budget.")

        if required is not None and required < date.today():
            self.add_error("required_date", "Select today or a future date.")

        return d

@require_http_methods(["GET", "POST"])
def listing_enquiry(request, pk):
    item = get_object_or_404(
        LivestockListing.objects.select_related("farm"),
        pk=pk,
        status="approved",
        availability="available",
        farm__status="Verified"
    )

    form = EnquiryForm(
        request.POST if request.method == "POST" else None,
        listing=item,
        initial={"budget_per_kg": item.asking_price_per_kg}
    )

    if request.method == "POST" and form.is_valid():
        enquiry = form.save(commit=False)
        enquiry.listing = item
        enquiry.status = "Pending"
        if request.user.is_authenticated:
            enquiry.submitted_by = request.user
        enquiry.save()
        return redirect(request.path + "?submitted=1")

    template = engines["django"].from_string("""
{% extends "marketplace/alx_base.html" %}
{% block title %}ALX | Livestock Purchase Enquiry{% endblock %}
{% block content %}
<main class="alx-page">
<h1>Livestock Purchase Enquiry</h1>

<div class="layout">
<div class="panel">
<span class="badge">VERIFIED FARM</span>
<h2>{{ item.livestock }} | {{ item.breed }}</h2>
{% if item.photo %}
<img src="{% url 'alx_listing_photo' item.pk %}"
alt="Livestock photograph"
style="width:100%;border-radius:10px;border:2px solid #C5A45D">
{% endif %}
<p>Listing reference: ALX-{{ item.pk }}</p>
<p>Farm: {{ item.farm.name }}</p>
<p>Location: {{ item.farm.lga }}, {{ item.farm.state }}</p>
<p>Available quantity: {{ item.quantity }}</p>
<p>Average weight: {{ item.average_weight }} kg</p>
<p class="price">&#8358;{{ item.asking_price_per_kg|floatformat:2 }}/kg</p>
</div>

<div class="panel">
<h2>Submit Purchase Enquiry</h2>
{% if submitted %}
<p class="success">Enquiry received. Pending management review.</p>
{% endif %}
<form method="post">
{% csrf_token %}
{{ form.as_p }}
<button type="submit">Submit Purchase Enquiry</button>
</form>
<p>Your contact details will be handled privately by management.</p>
<p>Submitting an enquiry does not confirm a purchase or reservation.</p>
<a href="/livestock-marketplace/">Return to Marketplace</a>
</div>
</div>
</main>
{% endblock %}
""")

    return HttpResponse(template.render({
        "item": item,
        "form": form,
        "submitted": request.GET.get("submitted") == "1"
    }, request))
