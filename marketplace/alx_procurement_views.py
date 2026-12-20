from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.core.paginator import Paginator
from .models import BuyerRequest


@require_GET
def buyer_procurement_api(request):

    if not request.user.is_authenticated:
        return JsonResponse(
            {"error": "Authentication required."},
            status=401
        )

    records = BuyerRequest.objects.filter(
        submitted_by=request.user
    ).order_by("-created_at", "-pk")

    paginator = Paginator(records, 25)
    page = paginator.get_page(request.GET.get("page", 1))

    results = [
        {
            "id": item.pk,
            "business": item.business,
            "location": item.location,
            "quantity": item.quantity,
            "min_weight": item.min_weight,
            "max_weight": item.max_weight,
            "budget_per_kg": item.budget_per_kg,
            "required_date": item.required_date,
            "status": item.status,
            "created_at": item.created_at,
        }
        for item in page.object_list
    ]

    return JsonResponse({
        "total_requests": paginator.count,
        "page": page.number,
        "total_pages": paginator.num_pages,
        "requests": results,
    })
