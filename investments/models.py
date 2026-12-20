
from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator


class InvestmentPortfolio(models.Model):
    investor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="investment_portfolios"
    )
    reference = models.CharField(max_length=40, unique=True)
    investment_type = models.CharField(
        max_length=20,
        choices=[
            ("fattening", "Fattening"),
            ("breeding", "Breeding")
        ]
    )
    start_date = models.DateField()
    active = models.BooleanField(default=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return self.reference


class LivestockAsset(models.Model):
    portfolio = models.ForeignKey(
        InvestmentPortfolio,
        on_delete=models.PROTECT,
        related_name="assets"
    )
    ear_tag = models.CharField(max_length=30)
    livestock = models.CharField(max_length=40, default="Pig")
    breed = models.CharField(max_length=80, blank=True)
    sex = models.CharField(max_length=20)
    acquisition_date = models.DateField()
    purchase_weight = models.DecimalField(
        max_digits=8, decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    status = models.CharField(
        max_length=20,
        default="active",
        choices=[
            ("active", "Active"),
            ("sold", "Sold"),
            ("transferred", "Transferred"),
            ("deceased", "Deceased")
        ]
    )

    def __str__(self):
        return self.ear_tag


class WeightRecord(models.Model):
    asset = models.ForeignKey(
        LivestockAsset,
        on_delete=models.PROTECT,
        related_name="weight_records"
    )
    recorded_date = models.DateField()
    weight = models.DecimalField(
        max_digits=8, decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-recorded_date", "-pk"]


class InvestmentTransaction(models.Model):
    portfolio = models.ForeignKey(
        InvestmentPortfolio,
        on_delete=models.PROTECT,
        related_name="transactions"
    )
    category = models.CharField(
        max_length=30,
        choices=[
            ("deposit", "Deposit"),
            ("purchase", "Livestock Purchase"),
            ("feed", "Feeding"),
            ("housing", "Housing"),
            ("medication", "Medication"),
            ("biosecurity", "Biosecurity"),
            ("water", "Water Supply"),
            ("breeding", "Breeding"),
            ("sale", "Livestock Sale"),
            ("settlement", "Investor Settlement"),
            ("other", "Other")
        ]
    )
    amount = models.DecimalField(
        max_digits=14, decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    transaction_date = models.DateField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
