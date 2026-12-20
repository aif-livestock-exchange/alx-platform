from django.db.models import Avg, Count, Min, Max
from .models import LivestockPriceReport


def market_price_analytics():
    reports = LivestockPriceReport.objects.filter(
        status__iexact="verified",
        basis__iexact="kg",
        price_type__iexact="completed",
        price__gt=0
    )

    trends = list(
        reports.values("report_date", "livestock", "grade")
        .annotate(
            average_price=Avg("price"),
            lowest_price=Min("price"),
            highest_price=Max("price"),
            reports=Count("id")
        )
        .order_by("report_date")
    )

    regions = list(
        reports.values("state", "livestock", "grade")
        .annotate(
            average_price=Avg("price"),
            reports=Count("id")
        )
        .order_by("state", "livestock", "grade")
    )

    return {
        "total_reports": reports.count(),
        "trends": trends,
        "regions": regions
    }
