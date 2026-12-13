
import secrets
from datetime import timedelta

from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth.hashers import make_password
from django.utils import timezone

from .models import EmailOTP


def generate_email_otp(user):

    otp = f"{secrets.randbelow(1000000):06d}"

    EmailOTP.objects.filter(
        user=user,
        verified=False
    ).delete()

    EmailOTP.objects.create(
        user=user,
        otp=make_password(otp),
        expires_at=timezone.now() + timedelta(minutes=5)
    )

    send_mail(
        subject="Smart Body Checkup - OTP Verification",

        message=f"""
Hello {user.first_name},

Your OTP is: {otp}

OTP Validity: 5 Minutes.

Please do not share this OTP with anyone.

Smart Body Checkup Team
""",

        from_email=settings.DEFAULT_FROM_EMAIL,

        recipient_list=[user.email],

        fail_silently=False
    )
