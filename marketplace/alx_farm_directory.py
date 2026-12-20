from django.shortcuts import render
from django.views.decorators.http import require_GET
from .models import Farm


@require_GET
def verified_farm_directory(request):
    farms = Farm.objects.filter(
        status__iexact="verified"
    ).order_by("name")

    return render(
        request,
        "marketplace/verified_farms.html",
        {"farms": farms}
    )
