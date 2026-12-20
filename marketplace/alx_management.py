
from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import permission_required
from .models import NewsSource, ALXMarketAlert

@staff_member_required
@permission_required(
    ("marketplace.view_newssource",
     "marketplace.view_alxmarketalert"),
    raise_exception=True
)
def market_oversight(request):
    return render(request, "marketplace/market_oversight.html", {
        "sources": NewsSource.objects.count(),
        "verified_sources": NewsSource.objects.filter(verified=True).count(),
        "alerts": ALXMarketAlert.objects.count(),
        "published_alerts": ALXMarketAlert.objects.filter(
            published=True, verified=True
        ).count(),
    })
