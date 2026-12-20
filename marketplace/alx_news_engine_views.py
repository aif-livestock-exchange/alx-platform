from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .alx_news_engine import newsroom_report


@require_GET
def newsroom_analytics_api(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return JsonResponse(
            {"error": "Staff access required"},
            status=403
        )

    return JsonResponse(newsroom_report())
