from django.http import JsonResponse
from django.core.paginator import Paginator
from django.views.decorators.http import require_GET
from .alx_search import search_listings


@require_GET
def marketplace_search_api(request):
    listings = search_listings(request.GET)
    paginator = Paginator(listings, 24)
    page = paginator.get_page(request.GET.get("page", 1))

    results = [
        {
            "id": item.pk,
            "farm": item.farm.name,
            "state": item.farm.state,
            "livestock": item.livestock,
            "breed": item.breed,
            "quantity": item.quantity,
            "average_weight": item.average_weight,
            "price_per_kg": item.asking_price_per_kg,
        }
        for item in page.object_list
    ]

    return JsonResponse({
        "total_results": paginator.count,
        "page": page.number,
        "total_pages": paginator.num_pages,
        "results": results,
    })
