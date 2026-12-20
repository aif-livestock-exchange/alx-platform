from django.contrib import admin
from .models import (
    InvestmentPortfolio,
    LivestockAsset,
    WeightRecord,
    InvestmentTransaction,
)


@admin.register(InvestmentPortfolio)
class InvestmentPortfolioAdmin(admin.ModelAdmin):
    list_display = ("reference", "investor", "investment_type", "start_date", "active")
    list_filter = ("investment_type", "active")
    search_fields = ("reference", "investor__username")


@admin.register(LivestockAsset)
class LivestockAssetAdmin(admin.ModelAdmin):
    list_display = ("ear_tag", "portfolio", "breed", "purchase_weight", "status")
    list_filter = ("status", "livestock", "sex")
    search_fields = ("ear_tag", "portfolio__reference")


@admin.register(WeightRecord)
class WeightRecordAdmin(admin.ModelAdmin):
    list_display = ("asset", "recorded_date", "weight")
    list_filter = ("recorded_date",)


@admin.register(InvestmentTransaction)
class InvestmentTransactionAdmin(admin.ModelAdmin):
    list_display = ("portfolio", "category", "amount", "transaction_date")
    list_filter = ("category", "transaction_date")
    readonly_fields = ("created_at",)

    def has_delete_permission(self, request, obj=None):
        return False
