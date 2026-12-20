from decimal import Decimal


def calculate_investment(
    purchase_cost,
    feed_cost,
    medication_cost,
    housing_cost,
    other_cost,
    current_weight,
    market_price,
    realised_revenue=None
):
    values = [
        purchase_cost, feed_cost, medication_cost,
        housing_cost, other_cost, current_weight,
        market_price
    ]

    values = [Decimal(str(value)) for value in values]

    if any(not value.is_finite() or value < 0 for value in values):
        raise ValueError("Inputs must be finite and non-negative.")

    purchase, feed, medication, housing, other, weight, price = values

    total_cost = purchase + feed + medication + housing + other
    market_value = weight * price

    estimated_profit = market_value - total_cost

    roi = (
        estimated_profit / total_cost * 100
        if total_cost else None
    )

    breakeven = total_cost / weight if weight else None

    realised_profit = None

    if realised_revenue is not None:
        revenue = Decimal(str(realised_revenue))

        if not revenue.is_finite() or revenue < 0:
            raise ValueError("Invalid realised revenue.")

        realised_profit = revenue - total_cost

    def rounded(value):
        return round(value, 2) if value is not None else None

    return {
        "total_investment": rounded(total_cost),
        "estimated_market_value": rounded(market_value),
        "estimated_profit": rounded(estimated_profit),
        "estimated_roi_percent": rounded(roi),
        "breakeven_price_per_kg": rounded(breakeven),
        "realised_profit": rounded(realised_profit)
    }
