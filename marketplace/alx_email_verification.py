
from django.core import signing
from django.utils.crypto import salted_hmac
from .models import ALXEmailVerification

TOKEN_SALT = "alx.email.verification.v1"
TOKEN_MAX_AGE = 86400

def token_payload(user):
    return {
        "uid": str(user.pk),
        "email_hash": salted_hmac(
            TOKEN_SALT, user.email
        ).hexdigest(),
    }

def generate_verification_token(user):
    if not user.pk or not user.email:
        raise ValueError("A saved account with an email is required.")

    return signing.dumps(
        token_payload(user),
        salt=TOKEN_SALT
    )

def verify_email_token(user, token):
    if not user.pk or not user.email:
        return False

    try:
        payload = signing.loads(
            token,
            salt=TOKEN_SALT,
            max_age=TOKEN_MAX_AGE
        )
    except signing.BadSignature:
        return False

    if payload != token_payload(user):
        return False

    ALXEmailVerification.objects.update_or_create(
        user=user,
        defaults={"verified_email": user.email}
    )
    return True

def is_email_verified(user):
    return ALXEmailVerification.objects.filter(
        user=user,
        verified_email=user.email
    ).exists()
