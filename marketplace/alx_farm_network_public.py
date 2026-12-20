from django.shortcuts import render
from .models import Farm

def farm_network(request):
    founding = Farm.objects.filter(
        name__iexact="Ayanshola International Farms"
    ).order_by("pk").first()

    farms = Farm.objects.filter(
        status="Verified"
    ).exclude(
        name__iexact="Ayanshola International Farms"
    ).exclude(
        name__icontains="Demonstration"
    ).order_by("name")

    return render(request, "marketplace/farm_network_public.html", {
        "founding": founding,
        "farms": farms,
    })
