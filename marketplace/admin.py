from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Farm
if not admin.site.is_registered(Farm):
    admin.site.register(Farm)

from .models import BuyerRequest

@admin.register(BuyerRequest)
class BuyerRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "business", "location", "quantity", "min_weight", "max_weight", "budget_per_kg", "required_date", "status")
    search_fields = ("name", "business", "phone", "location")
    list_filter = ("status", "required_date", "location")
    readonly_fields = ("created_at",)

from .models import LivestockPriceReport
admin.site.register(LivestockPriceReport)


from .models import LivestockPriceReport

if admin.site.is_registered(LivestockPriceReport):
    admin.site.unregister(LivestockPriceReport)

@admin.register(LivestockPriceReport)
class LivestockPriceReportAdmin(admin.ModelAdmin):
    list_display = ("livestock", "state", "market", "price", "basis", "price_type", "report_date", "status")
    list_filter = ("state", "livestock", "status", "price_type", "basis")
    search_fields = ("market", "state", "source")
    date_hierarchy = "report_date"
    ordering = ("-report_date",)
    actions = ("verify_reports", "reject_reports")

    @admin.action(description="Mark selected reports as verified")
    def verify_reports(self, request, queryset):
        queryset.update(status="verified")

    @admin.action(description="Reject selected reports")
    def reject_reports(self, request, queryset):
        queryset.update(status="rejected")


from django.contrib import admin
from .models import LivestockListing


from django import forms
from .listing_photos import normalise_photo

class ListingPhotoAdminForm(forms.ModelForm):
    photo = forms.FileField(
        required=False,
        widget=forms.FileInput(attrs={"accept": "image/jpeg,image/png"})
    )

    def clean_photo(self):
        return normalise_photo(self.cleaned_data.get("photo"))

    class Meta:
        model = LivestockListing
        fields = "__all__"

@admin.register(LivestockListing)
class LivestockListingAdmin(admin.ModelAdmin):
    form = ListingPhotoAdminForm
    list_display = (
        "livestock", "breed", "farm_name",
        "quantity", "average_weight",
        "asking_price_per_kg", "status", "availability"
    )
    list_filter = ("status", "availability", "livestock")
    search_fields = ("farm_name", "livestock", "breed")
    readonly_fields = ("created_at",)


from .models import BuyerRequest as ALXBuyerRequest

alx_request_admin = admin.site._registry.get(ALXBuyerRequest)

if alx_request_admin is not None:
    columns = tuple(alx_request_admin.list_display)
    if "listing" not in columns:
        alx_request_admin.list_display = columns + ("listing",)


from .models import NewsArticle

from django import forms
from .listing_photos import normalise_photo

class NewsCoverForm(forms.ModelForm):
    cover_photo = forms.FileField(
        required=False,
        widget=forms.FileInput(attrs={"accept": "image/jpeg,image/png"}),
        help_text="Authentic JPG or PNG photograph. Maximum 10 MB."
    )

    def clean_cover_photo(self):
        return normalise_photo(self.cleaned_data.get("cover_photo"))

    class Meta:
        model = NewsArticle
        fields = "__all__"

@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    form = NewsCoverForm
    list_display = (
        "title", "category", "author",
        "status", "featured", "published_at"
    )
    list_filter = ("category", "status", "featured")
    search_fields = ("title", "summary", "content")
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("-published_at",)
    date_hierarchy = "published_at"


from .models import NewsSource

if not admin.site.is_registered(NewsSource):
    @admin.register(NewsSource)
    class ALXNewsSourceAdmin(admin.ModelAdmin):
        list_display = ("name", "category", "country", "verified", "active")
        list_filter = ("verified", "active", "country", "category")
        search_fields = ("name", "website")


from .models import ALXMarketAlert

if not admin.site.is_registered(ALXMarketAlert):
    @admin.register(ALXMarketAlert)
    class ALXMarketAlertAdmin(admin.ModelAdmin):
        list_display = (
            "title", "category", "priority",
            "location", "verified", "published"
        )
        list_filter = (
            "category", "priority", "verified", "published"
        )
        search_fields = ("title", "location", "description")
        readonly_fields = ("created_at",)

from django.contrib import admin
from .models import ALXNotification


@admin.register(ALXNotification)
class ALXNotificationAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "recipient",
        "category",
        "is_read",
        "created_at"
    )

    list_filter = ("category", "is_read", "created_at")
    search_fields = ("title", "message", "recipient__username")
    readonly_fields = ("created_at",)

