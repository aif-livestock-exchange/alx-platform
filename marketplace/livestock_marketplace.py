
from django import forms
from django.http import HttpResponse
from django.shortcuts import redirect
from django.template import engines
from .models import LivestockListing

from .listing_photos import normalise_photo

class ListingForm(forms.ModelForm):
    photo = forms.FileField(
        required=False,
        label="Authentic livestock photograph",
        widget=forms.FileInput(attrs={"accept": "image/jpeg,image/png"}),
        help_text="JPG or PNG. Maximum 10 MB."
    )

    def clean_photo(self):
        return normalise_photo(self.cleaned_data.get("photo"))

    class Meta:
        model = LivestockListing
        fields = [
            "farm_name", "phone", "livestock", "breed",
            "quantity", "average_weight",
            "asking_price_per_kg", "description", "photo"
        ]

def livestock_marketplace(request):
    form = ListingForm(request.POST, request.FILES) if request.method == "POST" else ListingForm()

    if request.method == "POST" and form.is_valid():
        listing = form.save(commit=False)
        if request.user.is_authenticated:
            listing.submitted_by = request.user
        listing.save()
        return redirect(request.path + "?submitted=1")

    listings = LivestockListing.objects.filter(
        status="approved",
        availability="available",
        farm__status="Verified"
    ).select_related("farm").order_by("-created_at")

    from django.db.models import Q

    q = request.GET.get("q", "").strip()[:150]
    livestock = request.GET.get("livestock", "").strip()[:50]
    state = request.GET.get("state", "").strip()[:100]

    if q:
        listings = listings.filter(
            Q(livestock__icontains=q) |
            Q(breed__icontains=q) |
            Q(farm__name__icontains=q) |
            Q(farm__lga__icontains=q)
        )

    if livestock:
        listings = listings.filter(livestock__iexact=livestock)

    if state:
        listings = listings.filter(farm__state__iexact=state)

    listings = listings[:60]


    template = engines["django"].from_string('{% extends "marketplace/alx_base.html" %}\n{% block title %}ALX | Livestock Marketplace{% endblock %}\n{% block content %}\n<main class="alx-page">\n<h1>Livestock Marketplace</h1>\n\n<h2>Discover Available Livestock</h2>\n<style>\n.alx-market-search{\ndisplay:grid;\ngrid-template-columns:2fr 1fr 1fr auto;\nalign-items:end;\ngap:15px;\nbackground:white;\npadding:22px;\nborder-top:4px solid #C5A45D;\nborder-radius:10px;\nmargin:25px 0;\n}\n@media(max-width:800px){\n.alx-market-search{grid-template-columns:1fr}\n}\n</style>\n\n<form method="get" class="alx-market-search">\n<div>\n<label>Search livestock</label>\n<input name="q" value="{{ q }}" placeholder="Breed or farm name">\n</div>\n<div>\n<label>Livestock type</label>\n<input name="livestock" value="{{ livestock }}" placeholder="Pig, Goat, Cattle">\n</div>\n<div>\n<label>State</label>\n<input name="state" value="{{ state }}" placeholder="Kwara">\n</div>\n<div>\n<button type="submit">Search</button>\n<a href="/livestock-marketplace/">Reset</a>\n</div>\n</form>\n\n<p>Approved livestock listings from verified farms.</p>\n<div class="grid">\n{% for item in listings %}\n<div class="card">\n\n{% if item.photo %}\n<img src="{% url \'alx_listing_photo\' item.pk %}"\nalt="{{ item.livestock }} photograph"\nloading="lazy"\nstyle="width:100%;height:230px;object-fit:cover;border-radius:8px;border:2px solid #C5A45D;margin-bottom:15px">\n{% endif %}\n<span class="badge">Verified Farm</span>\n<h2>{{ item.livestock }} | {{ item.breed }}</h2>\n<p>{{ item.farm.name }}</p>\n<p>{{ item.farm.lga }}, {{ item.farm.state }}</p>\n<p>Available quantity: {{ item.quantity }}</p>\n<p>Average weight: {{ item.average_weight }} kg</p>\n<p class="price">&#8358;{{ item.asking_price_per_kg|floatformat:2 }}/kg</p>\n<p>{{ item.description }}</p>\n<a class="button" href="{% url \'alx_listing_enquiry\' item.pk %}">Enquire About This Listing</a>\n</div>\n{% empty %}\n<section>\n<h3>No matching livestock listings</h3>\n<p>Approved listings will appear here after management verification.</p>\n</section>\n{% endfor %}\n</div>\n<section id="submit">\n<h2>List Your Livestock</h2>\n<p>Submit your livestock details for management review. Your contact information is private.</p>\n{% if submitted %}\n<p><strong>Listing received. Pending management approval.</strong></p>\n{% endif %}\n<form method="post" enctype="multipart/form-data">\n{% csrf_token %}\n{{ form.as_p }}\n<button type="submit">Submit Livestock Listing</button>\n</form>\n</section>\n\n</main>\n{% endblock %}')
    return HttpResponse(template.render({
        "form": form,
        "listings": listings,
        "q": q,
        "livestock": livestock,
        "state": state,
        "submitted": request.GET.get("submitted") == "1"
    }, request))
