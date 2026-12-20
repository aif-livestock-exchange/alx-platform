import os
from .settings import *

DEBUG = False

SECRET_KEY = os.environ["ALX_SECRET_KEY"]

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ["ALX_ALLOWED_HOSTS"].split(",")
    if host.strip()
]

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get(
        "ALX_CSRF_TRUSTED_ORIGINS", ""
    ).split(",")
    if origin.strip()
]

SECURE_SSL_REDIRECT = True

SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"

CSRF_COOKIE_SECURE = True
CSRF_COOKIE_SAMESITE = "Lax"

SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"

X_FRAME_OPTIONS = "DENY"

STATIC_ROOT = BASE_DIR / "staticfiles"



# ALX PRODUCTION INFRASTRUCTURE

import dj_database_url

DATABASES = {
    "default": dj_database_url.parse(
        os.environ["DATABASE_URL"],
        conn_max_age=600,
        conn_health_checks=True,
    )
}

MIDDLEWARE = list(MIDDLEWARE)

whitenoise = "whitenoise.middleware.WhiteNoiseMiddleware"

if whitenoise not in MIDDLEWARE:
    position = MIDDLEWARE.index(
        "django.middleware.security.SecurityMiddleware"
    )
    MIDDLEWARE.insert(position + 1, whitenoise)

STORAGES = {
    **STORAGES,
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

SECURE_PROXY_SSL_HEADER = (
    "HTTP_X_FORWARDED_PROTO", "https"
)

MEDIA_ROOT = os.environ.get(
    "ALX_MEDIA_ROOT",
    str(BASE_DIR / "media")
)
