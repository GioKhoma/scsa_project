from celery import shared_task
from django.core.mail import send_mail


# 🔹 1. Sending Emails Asynchronously (📨)
# 📌 Problem: Sending an email in a view (e.g. after registration) makes the response slow.

# ✅ Celery solution: Offload email sending to the background.

@shared_task
def send_welcome_email(user_email):
    send_mail(
        subject='Welcome to our platform!',
        message='Thanks for signing up.',
        from_email='noreply@example.com',
        recipient_list=[user_email],
        fail_silently=False,
    )


from django.utils.timezone import now
from .models import FailedLoginAttempt

@shared_task
def log_failed_login(username, ip_address):
    FailedLoginAttempt.objects.create(
        username=username,
        ip_address=ip_address,
        timestamp=now()
    )
    print(f"[CELERY] Failed login for {username} from {ip_address}")


from django.utils.timezone import now
from datetime import timedelta
from django.contrib.auth import get_user_model

@shared_task
def check_inactive_users():
    User = get_user_model()
    threshold = now() - timedelta(minutes=5)  # inactive for more than 5 minutes

    inactive_users = User.objects.filter(is_active=True, last_login__lt=threshold)
    for user in inactive_users:
        # print("---------------------new---------------------------------")
        print(f"[BEAT] Inactive user detected: {user.get_full_name()} (last login: {user.last_login})")
        # Optionally deactivate them:
        # user.is_active = False
        # user.save()