from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_GET
from .models import BuyerRequest
from .alx_matching import find_matches


@require_GET
def buyer_matches_api(request, pk):
    if not request.user.is_authenticated:
        return JsonResponse(
            {"error": "Authentication required"},
            status=401
        )

    requests = BuyerRequest.objects.all()

    if not request.user.is_staff:
        requests = requests.filter(submitted_by=request.user)

    buyer_request = get_object_or_404(requests, pk=pk)

    if not buyer_request.listing_id:
        return JsonResponse({
            "request_id": pk,
            "matches": [],
            "message": "Livestock category must be confirmed before matching."
        })

    matches = find_matches(buyer_request)

    return JsonResponse({
        "request_id": pk,
        "total_matches": len(matches),
        "matches": matches
    })
