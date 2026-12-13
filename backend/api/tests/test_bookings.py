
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
    print(response.data)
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


@pytest.mark.django_db
def test_user_cannot_book_more_tickets_than_available():
    event = Event.objects.create(
        event_code="EVT202",
        name="Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=2,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="testuser2",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/book/",
        {"tickets": 3},
        format="json"
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 2

    assert Booking.objects.filter(event=event).count() == 0

@pytest.mark.django_db
def test_user_cannot_book_past_event():
    event = Event.objects.create(
        event_code="EVT203",
        name="Past Conference",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() - timedelta(days=1),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="past_event_user",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/book/",
        {"tickets": 2},
        format="json"
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 50
    assert Booking.objects.filter(event=event).count() == 0


@pytest.mark.django_db
def test_missing_tickets():
    event = Event.objects.create(
        event_code="EVT203",
        name="Past Conference",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() - timedelta(days=1),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="past_event_user",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/book/",
       
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 50
    assert Booking.objects.filter(event=event).count() == 0

    
@pytest.mark.django_db
def test_booking_no_tickets():
    event = Event.objects.create(
        event_code="EVT203",
        name="Past Conference",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() - timedelta(days=1),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="past_event_user",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/book/",
        {'tickets':0},format='json'
       
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 50
    assert Booking.objects.filter(event=event).count() == 0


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
    print(response.data)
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


@pytest.mark.django_db
def test_user_cannot_book_more_tickets_than_available():
    event = Event.objects.create(
        event_code="EVT202",
        name="Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=2,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="testuser2",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/book/",
        {"tickets": 3},
        format="json"
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 2

    assert Booking.objects.filter(event=event).count() == 0

@pytest.mark.django_db
def test_user_cannot_book_past_event():
    event = Event.objects.create(
        event_code="EVT203",
        name="Past Conference",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() - timedelta(days=1),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="past_event_user",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/book/",
        {"tickets": 2},
        format="json"
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 50
    assert Booking.objects.filter(event=event).count() == 0


@pytest.mark.django_db
def test_missing_tickets():
    event = Event.objects.create(
        event_code="EVT203",
        name="Past Conference",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() - timedelta(days=1),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="past_event_user",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/book/",
       
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 50
    assert Booking.objects.filter(event=event).count() == 0

@pytest.mark.django_db
def test_booking_no_tickets_rejects():
    event = Event.objects.create(
        event_code="EVT203",
        name="Past Conference",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() - timedelta(days=1),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="past_event_user",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/book/",
        {'tickets':0},format='json'
       
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 50
    assert Booking.objects.filter(event=event).count() == 0



    
@pytest.mark.django_db
def test_booking_negative_tickets_rejects():
    event = Event.objects.create(
        event_code="EVT203",
        name="Past Conference",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() - timedelta(days=1),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="past_event_user",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/book/",
        {'tickets':-2},format='json'
       
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 50
    assert Booking.objects.filter(event=event).count() == 0

@pytest.mark.django_db
def test_booking_decimal_tickets_rejects():
    event = Event.objects.create(
        event_code="EVT203",
        name="Past Conference",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() - timedelta(days=1),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="past_event_user",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/book/",
        {'tickets':'2.5'},format='json'
       
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 50
    assert Booking.objects.filter(event=event).count() == 0


@pytest.mark.django_db
def test_booking_non_numeric_tickets_rejects():
    event = Event.objects.create(
        event_code="EVT203",
        name="Past Conference",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() - timedelta(days=1),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="past_event_user",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/book/",
        {'tickets':'one'},format='json'
       
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 50
    assert Booking.objects.filter(event=event).count() == 0



@pytest.mark.django_db
def test_user_cannot_book_nonexistent_event():
    user = User.objects.create_user(
        username="unknown_event_user",
        password="StrongPassword123!"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        "/api/events/999999/book/",
        {"tickets": 1},
        format="json"
    )

    assert response.status_code == 404

    assert Booking.objects.count() == 0
    assert Event.objects.count() == 0

@pytest.mark.django_db
def test_unauthenticated_booking_rejects():
    event = Event.objects.create(
        event_code="EVT203",
        name="Past Conference",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() - timedelta(days=1),
        ticket_price=Decimal("500.00")
    )

    user = User.objects.create_user(
        username="past_event_user",
        password="StrongPassword123!"
    )

    client = APIClient()
    

    response = client.post(
        f"/api/events/{event.id}/book/",
        {'tickets':'one'},format='json'
       
    )

    assert response.status_code == 401

    event.refresh_from_db()
    assert event.available_seats == 50
    assert Booking.objects.filter(event=event).count() == 0