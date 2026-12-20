from django.test import TestCase
from django.urls import reverse
from .models import PartnershipApplication

class PartnershipTests(TestCase):
    def test_portal_loads(self):
        response = self.client.get(reverse("alx_partnerships:apply"))
        self.assertEqual(response.status_code, 200)

    def test_application_submission(self):
        response = self.client.post(
            reverse("alx_partnerships:apply"),
            {
                "business_name": "Test Farm",
                "contact_name": "Test Contact",
                "phone": "08000000000",
                "state": "Kwara",
                "location": "Ilorin",
                "purpose": "Farm Network",
                "contact_consent": "on",
            }
        )
        self.assertRedirects(response, reverse("alx_partnerships:thanks"))
        self.assertEqual(PartnershipApplication.objects.get().status, "Pending")

    def test_empty_application_rejected(self):
        self.client.post(reverse("alx_partnerships:apply"), {})
        self.assertEqual(PartnershipApplication.objects.count(), 0)
