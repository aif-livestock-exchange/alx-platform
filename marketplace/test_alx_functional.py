from django.test import TestCase, override_settings
from django.utils import timezone
from datetime import timedelta
from .models import ALXMarketAlert

@override_settings(
    ALLOWED_HOSTS=["testserver"],
    SECURE_SSL_REDIRECT=False
)
class ALXFunctionalTests(TestCase):

    def test_homepage(self):
        self.assertEqual(self.client.get("/").status_code, 200)

    def test_market_alerts_page(self):
        self.assertEqual(
            self.client.get("/market-alerts/").status_code, 200
        )

    def test_verified_alert_visibility(self):
        ALXMarketAlert.objects.create(
            title="ALX Verified Test Alert",
            category="price",
            description="Market testing",
            verified=True,
            published=True
        )

        response = self.client.get("/market-alerts/")
        self.assertContains(response, "ALX Verified Test Alert")

    def test_unverified_alert_hidden(self):
        ALXMarketAlert.objects.create(
            title="ALX Unverified Test Alert",
            category="price",
            description="Market testing",
            verified=False,
            published=True
        )

        response = self.client.get("/market-alerts/")
        self.assertNotContains(response, "ALX Unverified Test Alert")

    def test_expired_alert_hidden(self):
        ALXMarketAlert.objects.create(
            title="ALX Expired Test Alert",
            category="price",
            description="Market testing",
            verified=True,
            published=True,
            expires_at=timezone.now() - timedelta(days=1)
        )

        response = self.client.get("/market-alerts/")
        self.assertNotContains(response, "ALX Expired Test Alert")

    def test_unpublished_alert_hidden(self):
        ALXMarketAlert.objects.create(
            title="ALX Draft Test Alert",
            category="price",
            description="Market testing",
            verified=True,
            published=False
        )

        response = self.client.get("/market-alerts/")
        self.assertNotContains(response, "ALX Draft Test Alert")
