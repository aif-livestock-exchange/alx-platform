from .settings import *
import os
from django.core.exceptions import ImproperlyConfigured

DEBUG = False

SECRET_KEY = os.environ["ALX_SECRET_KEY"]
SECRET_KEY_FALLBACKS = []

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ["ALX_ALLOWED_HOSTS"].split(",")
    if host.strip()
]

if not ALLOWED_HOSTS or "*" in ALLOWED_HOSTS:
    raise ImproperlyConfigured("Explicit ALX hosts required.")

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get(
        "ALX_TRUSTED_ORIGINS", ""
    ).split(",")
    if origin.strip()
]

SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"

SECURE_HSTS_SECONDS = 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False

STATIC_ROOT = BASE_DIR / "staticfiles"

# ALX EMAIL CONFIGURATION

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = os.environ.get("ALX_EMAIL_HOST", "localhost")
EMAIL_PORT = int(os.environ.get("ALX_EMAIL_PORT", "587"))
EMAIL_HOST_USER = os.environ.get("ALX_EMAIL_USER", "")
EMAIL_HOST_PASSWORD = os.environ.get("ALX_EMAIL_PASSWORD", "")
EMAIL_USE_TLS = True
EMAIL_USE_SSL = False
EMAIL_TIMEOUT = 15

DEFAULT_FROM_EMAIL = os.environ.get(
    "ALX_EMAIL_FROM", "webmaster@localhost"
)
