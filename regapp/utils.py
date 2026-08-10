from django.core.mail import send_mail
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.utils.html import strip_tags


def send_email_view(email):
    subject=''
    message=''
    from_email='guntamadugupavankumar@gmail.com'
    repicient_list=[email]

    # Render HTML emal from template
    html_message=render_to_string('')

    plain_message=strip_tags(html_message)


    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=from_email,
            repicient_list=repicient_list,
            html_message=html_message,
            fail_silently=False,
        )
        return HttpResponse('Email sent successfully')
    except Exception as e:
        return HttpResponse(f"Error sending email: {str(e)}")

