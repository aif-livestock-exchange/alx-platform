from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.views.decorators.cache import never_cache
from .models import Farm, BuyerRequest


@never_cache
@require_GET
def account_notifications(request):

    if not request.user.is_authenticated:
        return JsonResponse(
            {"error": "Authentication required"},
            status=401
        )

    notifications = []

    farms = Farm.objects.filter(
        submitted_by=request.user
    ).order_by("-registered_at")[:20]

    for farm in farms:
        notifications.append({
            "category": "Farm Registration",
            "title": farm.name,
            "message": "Registration status: " + str(farm.status),
            "date": farm.registered_at,
        })

    requests = BuyerRequest.objects.filter(
        submitted_by=request.user
    ).order_by("-created_at")[:20]

    for item in requests:
        notifications.append({
            "category": "Procurement",
            "title": f"Buyer Request #{item.pk}",
            "message": "Request status: " + str(item.status),
            "date": item.created_at,
        })

    notifications.sort(
        key=lambda item: item["date"],
        reverse=True
    )

    return JsonResponse({
        "total": len(notifications),
        "notifications": notifications
    })
