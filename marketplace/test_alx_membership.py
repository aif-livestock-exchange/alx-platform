from django.test import TestCase, override_settings
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.core import mail

from .alx_email_verification import (
    generate_verification_token,
    is_email_verified,
)

@override_settings(
    ALLOWED_HOSTS=["testserver"],
    SECURE_SSL_REDIRECT=False,
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend"
)
class ALXMembershipTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="alxtestmember",
            email="member@example.com",
            password="ALXTestPassword2026!"
        )

    def test_registration(self):
        response = self.client.post(
            reverse("alx_account_register"),
            {
                "username": "newalxmember",
                "email": "newmember@example.com",
                "password1": "SecureMember2026!",
                "password2": "SecureMember2026!",
            }
        )
        self.assertEqual(response.status_code, 302)
        user = get_user_model().objects.get(username="newalxmember")
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    def test_login(self):
        response = self.client.post(
            reverse("alx_account_login"),
            {
                "username": "alxtestmember",
                "password": "ALXTestPassword2026!"
            }
        )
        self.assertRedirects(
            response, reverse("alx_account_dashboard")
        )

    def test_private_dashboard(self):
        response = self.client.get(reverse("alx_account_dashboard"))
        self.assertEqual(response.status_code, 302)

    def test_authenticated_dashboard(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("alx_account_dashboard"))
        self.assertEqual(response.status_code, 200)

    def test_verification_email(self):
        self.client.force_login(self.user)
        self.client.post(reverse("alx_request_verification"))
        self.assertEqual(len(mail.outbox), 1)

    def test_email_verification(self):
        self.client.force_login(self.user)
        token = generate_verification_token(self.user)
        self.client.post(reverse("alx_verify_email", args=[token]))
        self.assertTrue(is_email_verified(self.user))

    def test_invalid_token(self):
        self.client.force_login(self.user)
        self.client.post(
            reverse("alx_verify_email", args=["invalid-token"])
        )
        self.assertFalse(is_email_verified(self.user))

    def test_logout(self):
        self.client.force_login(self.user)
        self.client.post(reverse("alx_account_logout"))
        self.assertNotIn("_auth_user_id", self.client.session)
