from decimal import Decimal
from django.db.models import Sum, Prefetch
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.views.decorators.cache import never_cache
from .models import InvestmentPortfolio, LivestockAsset, WeightRecord


@never_cache
@require_GET
def investor_dashboard(request):

    if not request.user.is_authenticated:
        return JsonResponse(
            {"error": "Authentication required"},
            status=401
        )

    portfolios = InvestmentPortfolio.objects.filter(
        investor=request.user
    ).prefetch_related(
        Prefetch(
            "assets",
            queryset=LivestockAsset.objects.prefetch_related(
                Prefetch(
                    "weight_records",
                    queryset=WeightRecord.objects.order_by(
                        "-recorded_date", "-pk"
                    )
                )
            )
        )
    )

    results = []

    expense_categories = [
        "purchase", "feed", "housing", "medication",
        "biosecurity", "water", "breeding", "other"
    ]

    for portfolio in portfolios:

        totals = {
            row["category"]: row["total"]
            for row in portfolio.transactions.values(
                "category"
            ).annotate(total=Sum("amount"))
        }

        deposits = totals.get("deposit", Decimal("0"))
        revenue = totals.get("sale", Decimal("0"))
        settlements = totals.get("settlement", Decimal("0"))

        expenses = sum(
            (totals.get(c, Decimal("0")) for c in expense_categories),
            Decimal("0")
        )

        assets = []

        for asset in portfolio.assets.all():

            records = list(asset.weight_records.all())
            latest = records[0] if records else None

            weight = latest.weight if latest else asset.purchase_weight

            assets.append({
                "ear_tag": asset.ear_tag,
                "breed": asset.breed,
                "status": asset.status,
                "purchase_weight": asset.purchase_weight,
                "last_recorded_weight": weight,
                "weight_gain": weight - asset.purchase_weight,
                "last_weighed": (
                    latest.recorded_date if latest
                    else asset.acquisition_date
                ),
                "weight_history": [
                    {
                        "date": record.recorded_date,
                        "weight": record.weight
                    }
                    for record in reversed(records)
                ]
            })

        results.append({
            "reference": portfolio.reference,
            "investment_type": portfolio.investment_type,
            "start_date": portfolio.start_date,
            "active": portfolio.active,
            "total_assets": len(assets),
            "total_deposits": deposits,
            "total_expenses": expenses,
            "sales_revenue": revenue,
            "total_settlements": settlements,
            "recorded_cash_balance": (
                deposits + revenue - expenses - settlements
            ),
            "assets": assets,
        })

    return JsonResponse({
        "total_portfolios": len(results),
        "portfolios": results,
    })
