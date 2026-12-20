from django.db import models

class PartnershipApplication(models.Model):
    PURPOSES = [
        ("Farm Network", "Farm Network"),
        ("Founding Farm", "Founding Farm Programme"),
        ("Buyer Network", "Buyer Network"),
        ("Institutional", "Institutional Partnership"),
    ]

    STATUSES = [
        ("Pending", "Pending"),
        ("Under Review", "Under Review"),
        ("Approved", "Approved"),
        ("Declined", "Declined"),
    ]

    business_name = models.CharField(max_length=200)
    contact_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=30)
    email = models.EmailField(blank=True)
    state = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    livestock_type = models.CharField(max_length=150, blank=True)
    purpose = models.CharField(max_length=50, choices=PURPOSES)
    notes = models.TextField(blank=True)
    contact_consent = models.BooleanField(default=False)
    status = models.CharField(
        max_length=30, choices=STATUSES, default="Pending"
    )
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-submitted_at"]

    def __str__(self):
        return self.business_name
