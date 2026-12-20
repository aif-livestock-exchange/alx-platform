
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from django.urls import reverse
from .models import Farm, BuyerRequest, LivestockListing, LivestockPriceReport, NewsArticle
from django.utils import timezone

@staff_member_required
def management_dashboard(request):
    modules = [
        (
            "ALX Newsroom", NewsArticle,
            [
                ("Draft Articles", {"status": "draft"}),
                ("Published Articles", {
                    "status": "published",
                    "published_at__lte": timezone.now()
                }),
                ("Scheduled Articles", {
                    "status": "published",
                    "published_at__gt": timezone.now()
                }),
                ("Featured Publications", {
                    "featured": True,
                    "status": "published",
                    "published_at__lte": timezone.now()
                }),
                ("Archived Articles", {"status": "archived"})
            ]
        ),

        (
            "Farm Network", Farm,
            [
                ("Pending Registration", {"status": "Pending"}),
                ("Verified Farms", {"status": "Verified"}),
                ("Suspended Farms", {"status": "Suspended"})
            ]
        ),
        (
            "Livestock Marketplace", LivestockListing,
            [
                ("Pending Listings", {"status": "pending"}),
                ("Approved Listings", {"status": "approved"}),
                ("Available for Sale", {
                    "status": "approved",
                    "availability": "available",
                    "farm__status": "Verified"
                }),
                ("Reserved Livestock", {"availability": "reserved"}),
                ("Sold Listings", {"availability": "sold"})
            ]
        ),
        (
            "Buyer Management", BuyerRequest,
            [
                ("Pending Requests", {"status": "Pending"}),
                ("Approved Requests", {"status": "Approved"}),
                ("Completed Requests", {"status": "Completed"}),
                ("Cancelled Requests", {"status": "Cancelled"})
            ]
        ),
        (
            "Market Intelligence", LivestockPriceReport,
            [
                ("Pending Verification", {"status": "pending"}),
                ("Verified Reports", {"status": "verified"}),
                ("Rejected Reports", {"status": "rejected"})
            ]
        )
    ]

    sections = []

    for title, model, indicators in modules:
        opts = model._meta
        permission = opts.app_label + ".view_" + opts.model_name

        if not request.user.has_perm(permission):
            continue

        sections.append({
            "title": title,
            "total": model.objects.count(),
            "url": reverse(
                "admin:" + opts.app_label + "_" +
                opts.model_name + "_changelist"
            ),
            "metrics": [
                {"label": label, "value": model.objects.filter(**filters).count()}
                for label, filters in indicators
            ]
        })

    return render(
        request,
        "marketplace/management_dashboard.html",
        {"sections": sections}
    )
