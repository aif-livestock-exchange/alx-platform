from django.contrib import admin
from .models import PartnershipApplication

@admin.register(PartnershipApplication)
class PartnershipAdmin(admin.ModelAdmin):
    list_display = (
        "business_name", "purpose", "state",
        "status", "submitted_at"
    )
    list_filter = ("status", "purpose", "state")
    search_fields = ("business_name", "contact_name", "phone")
    readonly_fields = ("submitted_at",)
