from .settings import *
import os
import dj_database_url

DEBUG = False
SECRET_KEY = os.environ["ALX_SECRET_KEY"]
SECRET_KEY_FALLBACKS = []

HOST = os.environ["RENDER_EXTERNAL_HOSTNAME"]

ALLOWED_HOSTS = [HOST]
CSRF_TRUSTED_ORIGINS = ["https://" + HOST]

DATABASES = {
    "default": dj_database_url.parse(
        os.environ["DATABASE_URL"],
        conn_max_age=60
    )
}

MIDDLEWARE = list(MIDDLEWARE)
middleware = "whitenoise.middleware.WhiteNoiseMiddleware"
if middleware not in MIDDLEWARE:
    MIDDLEWARE.insert(1, middleware)

STATIC_ROOT = BASE_DIR / "staticfiles"

STORAGES = {
    **STORAGES,
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedStaticFilesStorage"
    }
}

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
X_FRAME_OPTIONS = "DENY"

EMAIL_BACKEND = "django.core.mail.backends.dummy.EmailBackend"
