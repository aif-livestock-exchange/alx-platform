
from django.shortcuts import render
from django.db.models import Q
from django.utils import timezone
from .models import ALXMarketAlert

def market_alerts(request):
    alerts = ALXMarketAlert.objects.filter(
        published=True,
        verified=True
    ).filter(
        Q(expires_at__isnull=True) |
        Q(expires_at__gt=timezone.now())
    )

    return render(request, "marketplace/market_alerts.html", {
        "alerts": alerts
    })
