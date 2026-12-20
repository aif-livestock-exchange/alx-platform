from decimal import Decimal
from .models import BuyerRequest, LivestockListing


def find_matches(buyer_request):
    listings = LivestockListing.objects.filter(
        status__iexact="verified",
        farm__status__iexact="verified",
        quantity__gte=buyer_request.quantity,
        average_weight__gte=buyer_request.min_weight,
        average_weight__lte=buyer_request.max_weight,
        asking_price_per_kg__lte=buyer_request.budget_per_kg
    ).select_related("farm")

    matches = []

    for listing in listings:
        availability = str(listing.availability).strip().lower()

        if availability != "available":
            continue

        if buyer_request.listing_id:
            if listing.livestock != buyer_request.listing.livestock:
                continue

        score = 60

        location = str(buyer_request.location).lower()
        state = str(listing.farm.state).lower()
        lga = str(listing.farm.lga).lower()

        if state and state in location:
            score += 20

        if lga and lga in location:
            score += 10

        if listing.farm.pfan_member:
            score += 10

        matches.append({
            "listing_id": listing.id,
            "farm": listing.farm.name,
            "livestock": listing.livestock,
            "breed": listing.breed,
            "quantity": listing.quantity,
            "average_weight": listing.average_weight,
            "price_per_kg": listing.asking_price_per_kg,
            "state": listing.farm.state,
            "score": score
        })

    return sorted(
        matches,
        key=lambda item: (-item["score"], item["price_per_kg"])
    )
