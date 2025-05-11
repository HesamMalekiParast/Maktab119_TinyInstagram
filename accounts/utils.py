import random
from django.core.mail import send_mail
from django.conf import settings

from accounts.models import CustomUser


def send_otp_email(email):
    otp = str(random.randint(100000, 999999))  # Generate OTP
    subject = 'Verify Your Email'
    message = f'Your OTP for email verification is: {otp}'
    email_from = settings.EMAIL_HOST_USER
    recipient_list = [email]

    send_mail(subject, message, email_from, recipient_list)  # Send email

    user_obj = CustomUser.objects.get(email=email)
    user_obj.otp = otp
    user_obj.save()
