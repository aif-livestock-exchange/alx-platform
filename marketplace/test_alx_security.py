from django.test import TestCase, override_settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission

@override_settings(
    ALLOWED_HOSTS=["testserver"],
    SECURE_SSL_REDIRECT=False
)
class ALXSecurityTests(TestCase):

    def test_public_market_alerts(self):
        response = self.client.get("/market-alerts/")
        self.assertEqual(response.status_code, 200)

    def test_anonymous_management_access(self):
        response = self.client.get("/management/market-oversight/")
        self.assertEqual(response.status_code, 302)

    def test_unauthorized_staff(self):
        user = get_user_model().objects.create_user(
            username="security_test_staff",
            password="TemporaryTestPassword123!",
            is_staff=True
        )
        self.client.force_login(user)
        response = self.client.get("/management/market-oversight/")
        self.assertEqual(response.status_code, 403)

    def test_authorized_staff(self):
        user = get_user_model().objects.create_user(
            username="security_test_manager",
            password="TemporaryTestPassword123!",
            is_staff=True
        )
        permissions = Permission.objects.filter(
            content_type__app_label="marketplace",
            codename__in=[
                "view_newssource",
                "view_alxmarketalert"
            ]
        )
        user.user_permissions.add(*permissions)
        self.client.force_login(user)
        response = self.client.get("/management/market-oversight/")
        self.assertEqual(response.status_code, 200)
