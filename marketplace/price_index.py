
from datetime import date, timedelta
from statistics import median
from collections import defaultdict
from django.shortcuts import render
from .models import LivestockPriceReport

def livestock_price_index(request):
    today = date.today()
    groups = defaultdict(lambda: [[], []])
    seen = set()

    reports = LivestockPriceReport.objects.filter(
        status="verified",
        basis="kg",
        price_type="completed",
        price__gt=0,
        report_date__range=(today-timedelta(days=59), today)
    )

    for r in reports:
        key = (r.livestock.strip().title(),
               r.state.strip().title(),
               r.grade.strip().title() or "Unspecified")
        source = r.source.strip().casefold()
        record = (key, source, r.market.strip().casefold(),
                  r.report_date, r.price)
        if not source or record in seen:
            continue
        seen.add(record)
        period = 0 if r.report_date >= today-timedelta(days=29) else 1
        groups[key][period].append((r.price, source))

    def benchmark(items):
        if len(items) >= 3 and len({x[1] for x in items}) >= 2:
            return median([x[0] for x in items])
        return None

    rows = []
    for key, periods in sorted(groups.items()):
        current = benchmark(periods[0])
        previous = benchmark(periods[1])
        index = round(current / previous * 100, 2) if current and previous and key[2] != "Unspecified" else None

        rows.append(dict(
            livestock=key[0], state=key[1], grade=key[2],
            price=current, index=index,
            change=index-100 if index is not None else None,
            samples=len(periods[0])
        ))

    return render(request, "marketplace/price_index.html", {"rows": rows})
