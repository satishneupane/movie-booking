from celery import shared_task
from django.utils import timezone
from .models import Seat

@shared_task
def release_expired_seats():
    expired = Seat.objects.filter(reserved_until__lt=timezone.now(), is_booked=False)
    expired.update(reserved_until=None)
