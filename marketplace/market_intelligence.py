
from django.shortcuts import render
from .models import LivestockPriceReport

def market_intelligence(request):
    reports = LivestockPriceReport.objects.filter(
        status="verified", price__gt=0
    ).order_by("-report_date", "-pk")

    groups = []
    for value, label in LivestockPriceReport._meta.get_field("price_type").choices:
        groups.append({
            "title": label,
            "reports": reports.filter(price_type=value)[:25]
        })

    return render(request, "marketplace/market_intelligence_v2.html", {"groups": groups})
