from django.shortcuts import render
from django.utils import timezone
from django.db.models import Sum
from datetime import timedelta

from .models import (
    LivestockPriceReport,
    LivestockListing,
    BuyerRequest,
    NewsArticle,
    ALXMarketAlert,
    Farm,
)

def intelligence_centre(request):
    today = timezone.localdate()
    now = timezone.now()

    reports = LivestockPriceReport.objects.filter(
        status="verified",
        report_date__lte=today,
        report_date__gte=today - timedelta(days=60)
    ).order_by("-report_date", "-pk")

    listings = LivestockListing.objects.filter(
        status="approved",
        availability="available",
        farm__status="Verified"
    )

    demand = BuyerRequest.objects.filter(
        status="Approved",
        required_date__gte=today
    )

    news = NewsArticle.objects.filter(
        status="published",
        published_at__lte=now
    ).order_by("-published_at")

    alerts = ALXMarketAlert.objects.filter(
        verified=True,
        published=True
    ).filter(
        models.Q(expires_at__isnull=True) |
        models.Q(expires_at__gt=now)
    )

    context = {
        "report_count": reports.count(),
        "farm_count": Farm.objects.filter(status="Verified").count(),
        "supply_count": listings.aggregate(total=Sum("quantity"))["total"] or 0,
        "demand_count": demand.aggregate(total=Sum("quantity"))["total"] or 0,
        "reports": reports[:50],
        "news": news[:6],
        "alerts": alerts[:5],
        "today": today,
    }

    return render(
        request,
        "marketplace/intelligence_centre.html",
        context
    )

from django.db import models
