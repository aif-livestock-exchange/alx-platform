from django.conf import settings as alx_settings
from django.db import models

class Farm(models.Model):
    submitted_by = models.ForeignKey(
        alx_settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="+"
    )

    name = models.CharField(max_length=150)
    owner = models.CharField(max_length=150)
    phone = models.CharField(max_length=25)
    state = models.CharField(max_length=100, default="Kwara")
    lga = models.CharField(max_length=100)
    capacity = models.PositiveIntegerField(default=0)
    pfan_member = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=[
        ("Pending", "Pending"),
        ("Verified", "Verified"),
        ("Suspended", "Suspended"),
    ], default="Pending")
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class BuyerRequest(models.Model):
    submitted_by = models.ForeignKey(
        alx_settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="+"
    )

    listing = models.ForeignKey(
        "LivestockListing",
        on_delete=models.PROTECT,
        null=True, blank=True,
        related_name="buyer_enquiries"
    )

    name = models.CharField(max_length=150)
    business = models.CharField(max_length=150, blank=True)
    phone = models.CharField(max_length=25)
    location = models.CharField(max_length=150)
    quantity = models.PositiveIntegerField()
    min_weight = models.PositiveIntegerField()
    max_weight = models.PositiveIntegerField()
    budget_per_kg = models.DecimalField(max_digits=10, decimal_places=2)
    required_date = models.DateField()
    status = models.CharField(max_length=20, choices=[
        ("Pending", "Pending"),
        ("Approved", "Approved"),
        ("Completed", "Completed"),
        ("Cancelled", "Cancelled"),
    ], default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


from django.db import models
from django.core.validators import MinValueValidator

class LivestockPriceReport(models.Model):
    livestock = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    market = models.CharField(max_length=150)
    grade = models.CharField(max_length=100, blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0.01)])
    basis = models.CharField(max_length=10, choices=[("kg","Per kg"),("head","Per animal")])
    price_type = models.CharField(max_length=20, choices=[('asking', 'Asking price'), ('completed', 'Completed sale'), ('buyer_offer', 'Buyer offer')])
    source = models.CharField(max_length=200)
    report_date = models.DateField()
    status = models.CharField(max_length=20, choices=[("pending","Pending"),("verified","Verified"),("rejected","Rejected")], default="pending")

    def __str__(self):
        return f"{self.livestock} - {self.state} - {self.price}"


from .listing_photos import ListingPhotoStorage

class LivestockListing(models.Model):
    submitted_by = models.ForeignKey(
        alx_settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="+"
    )

    farm = models.ForeignKey(
        Farm, on_delete=models.PROTECT,
        null=True, blank=True
    )
    farm_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=25)
    livestock = models.CharField(max_length=50)
    breed = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )
    average_weight = models.DecimalField(
        max_digits=8, decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    asking_price_per_kg = models.DecimalField(
        max_digits=12, decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    photo = models.ImageField(
        upload_to="livestock/",
        storage=ListingPhotoStorage(),
        blank=True
    )
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=[
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected")
    ], default="pending")
    availability = models.CharField(max_length=20, choices=[
        ("available", "Available"),
        ("reserved", "Reserved"),
        ("sold", "Sold")
    ], default="available")
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.status == "approved":
            if not self.farm or self.farm.status != "Verified":
                raise ValidationError("Select a verified farm before approval.")

    def __str__(self):
        return f"{self.livestock} - {self.farm_name}"


from django.utils import timezone
from django.core.validators import URLValidator

class NewsArticle(models.Model):
    cover_photo = models.ImageField(
        upload_to="news/",
        storage=ListingPhotoStorage(),
        blank=True
    )
    photo_credit = models.CharField(max_length=200, blank=True)

    CATEGORIES = [
        ("market", "Market Watch"),
        ("industry", "Industry News"),
        ("economics", "Farm Economics"),
        ("health", "Livestock Health"),
        ("policy", "Policy and Regulation"),
        ("education", "Farm Education"),
        ("network", "ALX Network Updates"),
        ("weekly", "Weekly Market Brief")
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    category = models.CharField(max_length=30, choices=CATEGORIES)
    summary = models.TextField(max_length=600)
    content = models.TextField()
    author = models.CharField(max_length=150, default="ALX Editorial Team")
    source_name = models.CharField(max_length=200, blank=True)
    source_url = models.URLField(
        blank=True,
        validators=[URLValidator(schemes=["http", "https"])]
    )
    featured = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=[
        ("draft", "Draft"),
        ("published", "Published"),
        ("archived", "Archived")
    ], default="draft")
    published_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class NewsSource(models.Model):
    name = models.CharField(max_length=200, unique=True)
    website = models.URLField()
    category = models.CharField(max_length=100)
    country = models.CharField(max_length=100, default="Nigeria")
    verified = models.BooleanField(default=False)
    active = models.BooleanField(default=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["name"]


class ALXMarketAlert(models.Model):
    CATEGORIES = [
        ("price", "Market Price Update"),
        ("feed", "Feed Price Alert"),
        ("disease", "Disease and Biosecurity"),
        ("demand", "Buyer Demand"),
        ("supply", "Livestock Availability"),
        ("policy", "Government Policy"),
        ("opportunity", "Business Opportunity"),
    ]

    PRIORITIES = [
        ("normal", "Normal"),
        ("important", "Important"),
        ("urgent", "Urgent"),
    ]

    title = models.CharField(max_length=220)
    category = models.CharField(max_length=30, choices=CATEGORIES)
    priority = models.CharField(max_length=20, choices=PRIORITIES, default="normal")
    location = models.CharField(max_length=150, blank=True)
    description = models.TextField()
    source_url = models.URLField(blank=True)
    verified = models.BooleanField(default=False)
    published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Market Alert"
        verbose_name_plural = "Market Alerts"


from django.conf import settings

class ALXEmailVerification(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="alx_email_verification"
    )
    verified_email = models.EmailField()
    verified_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.verified_email

    class Meta:
        verbose_name = "Email Verification"
        verbose_name_plural = "Email Verifications"

from django.conf import settings
from django.db import models


class ALXNotification(models.Model):

    CATEGORY_CHOICES = [
        ("account", "Account"),
        ("verification", "Verification"),
        ("marketplace", "Marketplace"),
        ("procurement", "Procurement"),
        ("security", "Security"),
        ("system", "System"),
    ]

    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="alx_notifications"
    )

    title = models.CharField(max_length=180)
    message = models.TextField()

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default="system"
    )

    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-pk"]

    def __str__(self):
        return self.title

