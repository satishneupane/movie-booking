from django.urls import path
from .views import MovieListCreateAPIView, ShowListCreateAPIView, SeatListAPIView, BookingCreateAPIView
from django.urls import path
from .views import seat_map_view, seat_map_page

urlpatterns = [
    path("seat-map/<int:show_id>/", seat_map_page, name="seat-map"),
    path('seat-map/<int:show_id>/', seat_map_view, name='seat-map'),
    path('movies/', MovieListCreateAPIView.as_view(), name='movie-list'),
    path('shows/', ShowListCreateAPIView.as_view(), name='show-list'),
    path('shows/<int:show_id>/seats/', SeatListAPIView.as_view(), name='seat-list'),
    path('bookings/', BookingCreateAPIView.as_view(), name='booking-create'),
]
