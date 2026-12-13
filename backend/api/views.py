
from django.contrib.auth.models import User
from django.utils import timezone

from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated

from .models import Event,Booking
from .serializers import UserSerializer, EventSerializer, BookingSerializer

from django.shortcuts import get_object_or_404
from rest_framework.exceptions import ValidationError, PermissionDenied

from rest_framework.response import Response
from rest_framework.views import APIView



class CreateUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]


class EventListCreateView(generics.ListCreateAPIView):
    serializer_class = EventSerializer
   

    def get_queryset(self):
        if self.request.user.is_staff:
                return Event.objects.all().order_by("date")
        return Event.objects.filter(
            date__gte=timezone.now()
        ).order_by("date")

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAdminUser()]

        return [AllowAny()]


class EventSearchView(generics.ListAPIView):
    serializer_class = EventSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        # Start with all upcoming events
        queryset = Event.objects.filter(
            date__gte=timezone.now()
        ).order_by("date")

        params = self.request.query_params

        # Search by name
        name = params.get("name")
        if name:
            queryset = queryset.filter(name__icontains=name)

        # Search by venue
        venue = params.get("venue")
        if venue:
            queryset = queryset.filter(venue__icontains=venue)

        # Search by category
        category = params.get("category")
        if category:
            queryset = queryset.filter(category__icontains=category)

        # Filter by date range
        date_from = params.get("date_from")
        date_to = params.get("date_to")

        if date_from:
            queryset = queryset.filter(date__date__gte=date_from)

        if date_to:
            queryset = queryset.filter(date__date__lte=date_to)

        # Filter by price range
        min_price = params.get("min_price")
        max_price = params.get("max_price")

        if min_price:
            queryset = queryset.filter(ticket_price__gte=min_price)

        if max_price:
            queryset = queryset.filter(ticket_price__lte=max_price)

        return queryset

class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAdminUser]

from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated

class BookingCreateView(generics.CreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        with transaction.atomic():
            event = get_object_or_404(
                Event.objects.select_for_update(),
                pk=self.kwargs["pk"],
            )
            tickets = serializer.validated_data["tickets"]

            if event.date < timezone.now():
                raise ValidationError({"event": "Cannot book tickets for a past event."})


            if tickets > event.available_seats:
                raise ValidationError({"tickets": "Not enough available seats."})
             

            event.available_seats -= tickets
            event.save(update_fields=["available_seats"])

            serializer.save(
                user=self.request.user,
                event=event,
                unit_price_at_booking=event.ticket_price,
                total_price=event.ticket_price * tickets,
            )


class MyBookingsView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(
            user=self.request.user
        ).order_by("-booked_at")


class CancelBookingView(generics.GenericAPIView):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        with transaction.atomic():
            booking = get_object_or_404(
                Booking.objects.select_for_update(),
                pk=self.kwargs["pk"]
            )

            # Check whether the logged-in user owns this booking
            if booking.user != request.user:
                raise PermissionDenied(
                    "You cannot cancel another user's booking."
                )

            # Prevent cancelling an already cancelled booking
            if booking.status == Booking.Status.CANCELLED:
                raise ValidationError(
                    {"booking": "This booking is already cancelled."}
                )

            # Prevent cancellation after the event has started
            event = Event.objects.select_for_update().get(
                pk=booking.event_id
            )

            if event.date <= timezone.now():
                raise ValidationError(
                    {"event": "Cannot cancel after the event has started."}
                )

            # Update booking status
            booking.status = Booking.Status.CANCELLED
            booking.save(update_fields=["status"])

            # Restore the available seats
            event.available_seats += booking.tickets
            event.save(update_fields=["available_seats"])

        return Response(
            {"message": "Booking cancelled successfully."},
            status=status.HTTP_200_OK
        )

class AddEventSeatsView(generics.GenericAPIView):
    permission_classes = [IsAdminUser]

    def post(self, request, *args, **kwargs):
        seats = request.data.get("seats")

        # Validate the number of seats
        if isinstance(seats, bool) or not isinstance(seats, int):
            raise ValidationError({
                "seats": "Enter a valid whole number."
            })

        if seats <= 0:
            raise ValidationError({
                "seats": "Seats must be greater than zero."
            })

        with transaction.atomic():
            event = get_object_or_404(
                Event.objects.select_for_update(),
                pk=self.kwargs["pk"]
            )

            event.available_seats += seats
            event.save(update_fields=["available_seats"])

        return Response(
            {
                "message": "Seats added successfully.",
                "available_seats": event.available_seats
            },
            status=status.HTTP_200_OK
        )
class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "id": request.user.id,
            "username": request.user.username,
            "is_staff": request.user.is_staff,
            "is_superuser": request.user.is_superuser,
        })

class UpdateEventSeatsView(generics.GenericAPIView):
    permission_classes = [IsAdminUser]

    def post(self, request, *args, **kwargs):
        seats = request.data.get("seats")

        if isinstance(seats, bool) or not isinstance(seats, int):
            raise ValidationError({
                "seats": "Enter a valid whole number."
            })

        if seats < 0:
            raise ValidationError({
                "seats": "Seats cannot be negative."
            })

        with transaction.atomic():
            event = get_object_or_404(
                Event.objects.select_for_update(),
                pk=self.kwargs["pk"]
            )

            booked_seats = sum(
                booking.tickets
                for booking in Booking.objects.filter(
                    event=event,
                    status=Booking.Status.CONFIRMED
                )
            )

            if seats < booked_seats:
                raise ValidationError({
                    "seats": (
                        f"Cannot set capacity below "
                        f"{booked_seats} confirmed bookings."
                    )
                })

            event.available_seats = seats - booked_seats
            event.save(update_fields=["available_seats"])

        return Response({
            "message": "Event capacity updated successfully.",
            "available_seats": event.available_seats
        })

class ReduceEventSeatsView(generics.GenericAPIView):
    permission_classes = [IsAdminUser]

    def post(self, request, *args, **kwargs):
        seats = request.data.get("seats")

        if isinstance(seats, bool) or not isinstance(seats, int):
            raise ValidationError({
                "seats": "Enter a valid whole number."
            })

        if seats <= 0:
            raise ValidationError({
                "seats": "Seats must be greater than zero."
            })

        with transaction.atomic():
            event = get_object_or_404(
                Event.objects.select_for_update(),
                pk=self.kwargs["pk"]
            )

            if seats > event.available_seats:
                raise ValidationError({
                    "seats": "Cannot reduce more seats than are currently available."
                })

            event.available_seats -= seats
            event.save(update_fields=["available_seats"])

        return Response({
            "message": "Available seats reduced successfully.",
            "available_seats": event.available_seats
        }, status=status.HTTP_200_OK)