from django.db import models

# Create your models here.

from django.db import models
from django.conf import settings
from django.utils import timezone

class Movie(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    duration = models.IntegerField(help_text="Duration in minutes")

    def __str__(self):
        return self.title

#Seat tracks availability & booking keeps confirmed seats(a user can book multiple seats at a time)
class Show(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='shows')
    theater = models.CharField(max_length=100)
    start_time = models.DateTimeField()
    total_seats = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.movie.title} at {self.start_time}"

class Seat(models.Model):
    show = models.ForeignKey(Show, on_delete=models.CASCADE, related_name='seats')
    row = models.CharField(max_length=3)
    column = models.IntegerField()
    is_booked = models.BooleanField(default=False)
    reserved_until = models.DateTimeField(null=True, blank=True)

    def is_available(self):
        if self.is_booked:
            return False
        if self.reserved_until and self.reserved_until < timezone.now():
            return False
        return True


class Booking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    show = models.ForeignKey(Show, on_delete=models.CASCADE)
    seats = models.ManyToManyField(Seat)
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking {self.id} for {self.user.username}"




