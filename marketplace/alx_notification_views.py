from django.views.decorators.csrf import ensure_csrf_cookie
from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.cache import never_cache
from .models import ALXNotification


@never_cache
@require_GET
@ensure_csrf_cookie
def notification_api(request):

    if not request.user.is_authenticated:
        return JsonResponse({"error": "Authentication required"}, status=401)

    records = ALXNotification.objects.filter(
        recipient=request.user
    )

    return JsonResponse({
        "total": records.count(),
        "unread": records.filter(is_read=False).count(),
        "notifications": list(
            records.values(
                "id", "title", "message",
                "category", "is_read", "created_at"
            )[:50]
        )
    })


@never_cache
@require_POST
def notification_read(request, pk):

    if not request.user.is_authenticated:
        return JsonResponse({"error": "Authentication required"}, status=401)

    updated = ALXNotification.objects.filter(
        pk=pk,
        recipient=request.user
    ).update(is_read=True)

    if not updated:
        return JsonResponse({"error": "Notification not found"}, status=404)

    return JsonResponse({"success": True})

