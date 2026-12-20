from .settings_production import *
import os

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ["ALX_DB_NAME"],
        "USER": os.environ["ALX_DB_USER"],
        "PASSWORD": os.environ["ALX_DB_PASSWORD"],
        "HOST": os.environ["ALX_DB_HOST"],
        "PORT": os.environ.get("ALX_DB_PORT", "5432"),
        "CONN_MAX_AGE": 0,
        "OPTIONS": {
            "sslmode": "verify-full",
        },
    }
}

if os.environ.get("ALX_DB_SSLROOTCERT"):
    DATABASES["default"]["OPTIONS"]["sslrootcert"] = (
        os.environ["ALX_DB_SSLROOTCERT"]
    )