from django.http import JsonResponse
from .alx_analytics import market_price_analytics


def market_analytics_api(request):
    return JsonResponse(market_price_analytics())
