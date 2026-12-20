import json
from pathlib import Path
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_GET


@require_GET
def newsroom_review_api(request):

    if not request.user.is_authenticated or not request.user.is_staff:
        return JsonResponse(
            {"error": "Staff access required"},
            status=403
        )

    file = Path(settings.BASE_DIR) / "alx_data" / "news_collection.json"

    items = []

    if file.exists():
        try:
            items = json.loads(file.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return JsonResponse(
                {"error": "Review queue unavailable"},
                status=503
            )

    return JsonResponse({
        "total_collected": len(items),
        "pending_review": sum(
            item.get("review_status") == "Pending"
            for item in items
        ),
        "articles": items
    })
