
from decimal import Decimal
from django import forms
from django.shortcuts import render

class ProfitForm(forms.Form):
    animals = forms.IntegerField(label="Number of animals", min_value=1, max_value=100000)
    purchase = forms.DecimalField(label="Purchase cost per animal (NGN)", min_value=0, max_digits=14, decimal_places=2)
    weight = forms.DecimalField(label="Expected sale weight per animal (kg)", min_value=Decimal("0.01"), max_digits=10, decimal_places=2)
    price = forms.DecimalField(label="Expected selling price per kg (NGN)", min_value=0, max_digits=14, decimal_places=2)
    feed = forms.DecimalField(label="Daily feed per animal (kg)", min_value=0, max_digits=10, decimal_places=3)
    feed_price = forms.DecimalField(label="Feed cost per kg (NGN)", min_value=0, max_digits=14, decimal_places=2)
    days = forms.IntegerField(label="Feeding duration (days)", min_value=0, max_value=3650)
    expenses = forms.DecimalField(label="Other expenses for all animals (NGN)", min_value=0, initial=0, max_digits=14, decimal_places=2)

def profitability_calculator(request):
    from django import forms
    from decimal import Decimal

    class EnhancedProfitForm(ProfitForm):
        starting_weight = forms.DecimalField(
            required=False, min_value=0,
            label="Starting weight per animal (kg)"
        )

        def clean(self):
            d = super().clean()
            for key in ("animals", "weight"):
                if d.get(key) is not None and d[key] <= 0:
                    self.add_error(key, "Enter a value greater than zero.")

            for key in ("purchase", "feed", "days", "feed_price", "expenses", "price"):
                if d.get(key) is not None and d[key] < 0:
                    self.add_error(key, "Enter a non-negative value.")

            start = d.get("starting_weight")
            weight = d.get("weight")
            if start is not None and weight is not None and start >= weight:
                self.add_error("starting_weight", "Starting weight must be below selling weight.")
            return d

    form = EnhancedProfitForm(request.POST if request.method == "POST" else None)
    results = None

    if form.is_valid():
        d = form.cleaned_data
        n = Decimal(str(d["animals"]))
        purchase = n * Decimal(str(d["purchase"]))
        feed_qty = n * Decimal(str(d["feed"])) * Decimal(str(d["days"]))
        feed_cost = feed_qty * Decimal(str(d["feed_price"]))
        expenses = Decimal(str(d["expenses"]))
        weight = Decimal(str(d["weight"]))
        total = purchase + feed_cost + expenses
        revenue = n * weight * Decimal(str(d["price"]))
        profit = revenue - total
        start = d.get("starting_weight")
        gain = n * (weight - start) if start is not None else None

        results = {
            "revenue": revenue,
            "purchase": purchase,
            "feed_qty": feed_qty,
            "feed_cost": feed_cost,
            "expenses": expenses,
            "total": total,
            "profit": profit,
            "per_animal": profit / n,
            "breakeven": total / (n * weight),
            "roi": profit / total * 100 if total else None,
            "margin": profit / revenue * 100 if revenue else None,
            "gain_cost": feed_cost / gain if gain else None,
            "status": "Profitable" if profit > 0 else "Loss" if profit < 0 else "Break-even"
        }

    return render(request, "marketplace/profitability_v2.html", {
        "form": form, "results": results
    })
