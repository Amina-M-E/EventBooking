
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator


class Event(models.Model):

    event_code = models.CharField(
        max_length=50,
        unique=True
    )

    name = models.CharField(max_length=200)

    venue = models.CharField(max_length=200)

    category = models.CharField(max_length=100)

    available_seats = models.PositiveIntegerField()

    date = models.DateTimeField()

    ticket_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    def __str__(self):
        return self.name


class Booking(models.Model):

    class Status(models.TextChoices):
        CONFIRMED = 'confirmed', 'Confirmed'
        CANCELLED = 'cancelled', 'Cancelled'

    tickets = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    unit_price_at_booking = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    total_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    booked_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.CONFIRMED
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    def __str__(self):
        return f"{self.user} - {self.event} ({self.status})"
