from django.utils import timezone
from celery import shared_task
from .utils import send_html_email

@shared_task
def send_welcome_email_task(fname, lname, email):
    context = {
        'first_name': fname,
        'last_name': lname,
        'current_year': timezone.now().year,
    }
    send_html_email(
        subject="Welcome to Our Platform!",
        to_email=email,
        template_name='welcome_email.html',
        context=context
    )
    return f"Welcome email sent to {email}"
