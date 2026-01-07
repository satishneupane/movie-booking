
# Create your views here.
from rest_framework import generics
from .models import Movie, Show, Seat
from .serializers import MovieSerializer, ShowSerializer, SeatSerializer, BookingSerializer
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import render
from django.utils import timezone
from .tasks import release_expired_seats
from datetime import timedelta

def seat_map_page(request, show_id):
    return render(request, "movies/seat_map.html", {"show_id": show_id})

class MovieListCreateAPIView(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

class ShowListCreateAPIView(generics.ListCreateAPIView):
    queryset = Show.objects.all()
    serializer_class = ShowSerializer

class SeatListAPIView(generics.ListAPIView):
    serializer_class = SeatSerializer

    def get_queryset(self):
        show_id = self.kwargs["show_id"]
        return Seat.objects.filter(
            show_id=show_id,
            is_booked=False
        ).exclude(
            reserved_until__gt=timezone.now() #This condition excludes seats still on hold
        ).order_by("row", "column")

class BookingCreateAPIView(generics.CreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

def seat_map_view(request, show_id):
    return render(request, "movies/seat_map.html", {"show_id": show_id})

def hold_seat_for_user(user, show_id, seat_ids):
    hold_until = timezone.now() + timedelta(minutes=10) #10 minutes holds
    seats = Seat.objects.filter(id_in=seat_ids, show_id=show_id, is_booked=False)

    for seat in seats:
        seat.reserved_until = hold_until
        seat.save()

    #Schedule cleanup
    release_expired_seats.apply_async(countdown=600)
    return seats