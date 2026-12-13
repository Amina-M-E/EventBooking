
from datetime import timedelta
from decimal import Decimal

import pytest
from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework.test import APIClient

from api.models import Event, Booking


@pytest.mark.django_db
def test_user_can_book_tickets():
    # Arrange: create an upcoming event
    event = Event.objects.create(
        event_code="EVT201",
        name="Tech Conference",
        venue="Kochi",
        category="Technology",
        available_seats=100,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("1000.00")
    )

    # Create a normal user
    user = User.objects.create_user(
        username="testuser",
        password="StrongPassword123!"
    )

    # Authenticate the user
    client = APIClient()
    client.force_authenticate(user=user)

    # Act: book 2 tickets
    response = client.post(
        f"/api/events/{event.id}/book/",
        {"tickets": 2},
        format="json"
    )

    # Assert: booking was successful
    assert response.status_code == 201

    # Check that available seats decreased
    event.refresh_from_db()
    assert event.available_seats == 98

    # Check the booking record
    booking = Booking.objects.get(user=user, event=event)

    assert booking.tickets == 2
    assert booking.unit_price_at_booking == Decimal("1000.00")
    assert booking.total_price == Decimal("2000.00")
    assert booking.status == "confirmed"

