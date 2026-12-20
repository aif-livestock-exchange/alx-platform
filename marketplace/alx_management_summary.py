from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.views.decorators.cache import never_cache
from .models import Farm, LivestockListing, BuyerRequest
from .models import LivestockPriceReport, NewsArticle


@never_cache
@require_GET
def management_summary(request):

    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required"}, status=401)

    if not request.user.is_staff:
        return JsonResponse({"error": "Access denied"}, status=403)

    return JsonResponse({
        "farms": {
            "total": Farm.objects.count(),
            "verified": Farm.objects.filter(status__iexact="verified").count(),
            "pending": Farm.objects.filter(status__iexact="pending").count(),
        },
        "marketplace": {
            "total": LivestockListing.objects.count(),
            "verified": LivestockListing.objects.filter(status__iexact="verified").count(),
        },
        "procurement": {
            "total": BuyerRequest.objects.count(),
            "pending": BuyerRequest.objects.filter(status__iexact="pending").count(),
        },
        "market_intelligence": {
            "total_reports": LivestockPriceReport.objects.count(),
            "verified_reports": LivestockPriceReport.objects.filter(status__iexact="verified").count(),
        },
        "newsroom": {
            "total_articles": NewsArticle.objects.count(),
        },
    })
