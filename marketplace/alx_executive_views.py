from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.views.decorators.cache import never_cache
from django.db.models import Sum
from .models import (
    Farm,
    LivestockListing,
    BuyerRequest,
    LivestockPriceReport,
    NewsArticle,
    ALXNotification,
)


@never_cache
@require_GET
def executive_analytics_api(request):

    if not request.user.is_authenticated:
        return JsonResponse({"error": "Authentication required"}, status=401)

    if not request.user.is_staff:
        return JsonResponse({"error": "Access denied"}, status=403)

    verified_listings = LivestockListing.objects.filter(
        status__iexact="verified",
        availability__iexact="available",
        farm__status__iexact="verified"
    )

    return JsonResponse({
        "farms": {
            "total": Farm.objects.count(),
            "verified": Farm.objects.filter(status__iexact="verified").count(),
            "pending": Farm.objects.filter(status__iexact="pending").count(),
            "suspended": Farm.objects.filter(status__iexact="suspended").count(),
        },
        "marketplace": {
            "total_listings": LivestockListing.objects.count(),
            "available_verified_listings": verified_listings.count(),
            "available_animals": verified_listings.aggregate(
                total=Sum("quantity")
            )["total"] or 0,
        },
        "procurement": {
            "total_requests": BuyerRequest.objects.count(),
            "pending_requests": BuyerRequest.objects.filter(
                status__iexact="pending"
            ).count(),
        },
        "intelligence": {
            "price_reports": LivestockPriceReport.objects.count(),
            "verified_reports": LivestockPriceReport.objects.filter(
                status__iexact="verified"
            ).count(),
            "news_articles": NewsArticle.objects.count(),
        },
        "communications": {
            "notifications": ALXNotification.objects.count(),
            "unread": ALXNotification.objects.filter(is_read=False).count(),
        },
    })
