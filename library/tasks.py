from django.utils import timezone
from celery import shared_task
from celery.schedules import crontab
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass


# todo: fix crontab
@shared_task(crontab(minute=0, hour='0'))
def check_overdue_loans():
    today = timezone.now().date()
    loans = Loan.objects.filter(is_returned=False,
                                due_date__lt=today)

    for loan in loans:
        send_email(
            subject=f"Overdue book: {loan.due_date}",
            from_email="admin@library.com",
            recipient_list=[loan.member.user.email],
        )