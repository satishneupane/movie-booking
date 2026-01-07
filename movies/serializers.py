from rest_framework import serializers
from .models import Movie, Show, Seat, Booking
from django.db import transaction

class ShowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Show
        fields = "__all__"

class MovieSerializer(serializers.ModelSerializer):
    shows = ShowSerializer(many=True, read_only=True)

    class Meta:
        model = Movie
        fields = "__all__"
# Seats are marked as booked & added to booking record

class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        # Include new fields for row and column
        fields = ["id", "row", "column", "is_booked"]


class BookingSerializer(serializers.ModelSerializer):
    seats = serializers.PrimaryKeyRelatedField(queryset=Seat.objects.all(), many=True)

    class Meta:
        model = Booking
        fields = ['id', 'user', 'show', 'seats', 'booked_at']
        read_only_fields = ['user', 'booked_at']

    def create(self, validated_data):
        seats = validated_data.pop('seats')

        with transaction.atomic():
            #Refresh seats from DB and ensure all are available
         for seat in seats:
             seat_db = Seat.objects.select_for_update().get(id=seat.id)
             if seat_db.is_booked:
                raise serializers.ValidationError({"seat": f"Seat {seat_db.seat_number} is already booked!"})
        booking = Booking.objects.create(**validated_data)
        for seat in seats:
            seat.is_booked = True
            seat.save()
            booking.seats.add(seat)
        return booking

