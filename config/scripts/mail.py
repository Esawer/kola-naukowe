from django.conf import settings
from django.core.mail import EmailMessage, send_mail
from django.template.loader import render_to_string
from django.utils.html import escape


def send_email(mail, name):
    html_content = render_to_string('emails/user_mail.html', {
        'name': name,
        'mail': mail,
    })

    message = EmailMessage(
        subject="Twój zapis",
        body=html_content,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[mail],
    )
    message.content_subtype = "html"
    message.send()


def contact_mail(mail, message):
    html_content = render_to_string('emails/contact_mail.html', {
        'mail': mail,
        'message': message
    })

    message = EmailMessage(
        subject= f"Pytanie - {mail}",
        body=html_content,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[settings.CONTACT_EMAIL],
    )
    message.content_subtype = "html"
    message.send()
