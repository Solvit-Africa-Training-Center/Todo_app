from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

def send_html_email(subject, to_email, template_name, context):
    """
    Sends an HTML email using Django's email system.

    Args:
        subject (str): Subject line of the email.
        to_email (str): Recipient email address.
        template_name (str): Path to the email template.
        context (dict): Context dictionary to render in the template.
    """
    html_content = render_to_string(template_name, context)

    email = EmailMultiAlternatives(
        subject=subject,
        body="This email requires an HTML viewer.",
        to=[to_email]
    )
    email.attach_alternative(html_content, "text/html")
    email.send()
