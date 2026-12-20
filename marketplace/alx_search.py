from decimal import Decimal, InvalidOperation
from django.db.models import Q
from .models import LivestockListing


def search_listings(params):
    listings = LivestockListing.objects.filter(
        status__iexact="verified",
        availability__iexact="available",
        farm__status__iexact="verified"
    ).select_related("farm")

    keyword = params.get("q", "").strip()
    livestock = params.get("livestock", "").strip()
    breed = params.get("breed", "").strip()
    state = params.get("state", "").strip()

    if keyword:
        listings = listings.filter(
            Q(livestock__icontains=keyword) |
            Q(breed__icontains=keyword) |
            Q(farm__name__icontains=keyword)
        )

    if livestock:
        listings = listings.filter(livestock__iexact=livestock)

    if breed:
        listings = listings.filter(breed__icontains=breed)

    if state:
        listings = listings.filter(farm__state__iexact=state)

    filters = {
        "min_weight": "average_weight__gte",
        "max_weight": "average_weight__lte",
        "max_price": "asking_price_per_kg__lte",
        "quantity": "quantity__gte",
    }

    for parameter, field in filters.items():
        value = params.get(parameter, "").strip()

        if value:
            try:
                number = Decimal(value)
                if number.is_finite() and 0 < number <= 1000000000:
                    listings = listings.filter(**{field: number})
            except (InvalidOperation, ValueError):
                pass

    sorting = {
        "price_low": "asking_price_per_kg",
        "price_high": "-asking_price_per_kg",
        "weight": "-average_weight",
        "latest": "-created_at",
    }

    return listings.order_by(
        sorting.get(params.get("sort"), "-created_at"),
        "pk"
    )
