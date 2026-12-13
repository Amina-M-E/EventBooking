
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



@pytest.mark.django_db
def test_user_can_view_own_bookings():
    user = User.objects.create_user(
        username="booking_user",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT301",
        name="Python Conference",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    booking = Booking.objects.create(
        user=user,
        event=event,
        tickets=2,
        unit_price_at_booking=Decimal("500.00"),
        total_price=Decimal("1000.00")
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.get("/api/bookings/me/")

    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]["id"] == booking.id


@pytest.mark.django_db
def test_user_cannot_view_other_users_bookings():
    user1 = User.objects.create_user(
        username="user_one",
        password="StrongPassword123!"
    )

    user2 = User.objects.create_user(
        username="user_two",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT302",
        name="Django Workshop",
        venue="Kochi",
        category="Technology",
        available_seats=50,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    Booking.objects.create(
        user=user2,
        event=event,
        tickets=3,
        unit_price_at_booking=Decimal("500.00"),
        total_price=Decimal("1500.00")
    )

    client = APIClient()
    client.force_authenticate(user=user1)

    response = client.get("/api/bookings/me/")

    assert response.status_code == 200
    assert len(response.data) == 0


@pytest.mark.django_db
def test_user_can_cancel_own_booking():
    user = User.objects.create_user(
        username="cancel_user",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT401",
        name="Python Workshop",
        venue="Kochi",
        category="Technology",
        available_seats=48,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    booking = Booking.objects.create(
        user=user,
        event=event,
        tickets=2,
        unit_price_at_booking=Decimal("500.00"),
        total_price=Decimal("1000.00")
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/bookings/{booking.id}/cancel/"
    )

    assert response.status_code == 200

    booking.refresh_from_db()
    event.refresh_from_db()

    assert booking.status == "cancelled"
    assert event.available_seats == 50


@pytest.mark.django_db
def test_user_cannot_cancel_another_users_booking():
    owner = User.objects.create_user(
        username="booking_owner",
        password="StrongPassword123!"
    )

    other_user = User.objects.create_user(
        username="other_user",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT402",
        name="Django Workshop",
        venue="Kochi",
        category="Technology",
        available_seats=48,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    booking = Booking.objects.create(
        user=owner,
        event=event,
        tickets=2,
        unit_price_at_booking=Decimal("500.00"),
        total_price=Decimal("1000.00")
    )

    client = APIClient()
    client.force_authenticate(user=other_user)

    response = client.post(
        f"/api/bookings/{booking.id}/cancel/"
    )

    assert response.status_code == 403

    booking.refresh_from_db()
    event.refresh_from_db()

    assert booking.status == "confirmed"
    assert event.available_seats == 48

@pytest.mark.django_db
def test_user_cannot_cancel_booking_after_event_started():
    user = User.objects.create_user(
        username="late_cancel_user",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT403",
        name="Past Python Workshop",
        venue="Kochi",
        category="Technology",
        available_seats=48,
        date=timezone.now() - timedelta(minutes=10),
        ticket_price=Decimal("500.00")
    )

    booking = Booking.objects.create(
        user=user,
        event=event,
        tickets=2,
        unit_price_at_booking=Decimal("500.00"),
        total_price=Decimal("1000.00")
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/bookings/{booking.id}/cancel/"
    )

    assert response.status_code == 400

    booking.refresh_from_db()
    event.refresh_from_db()

    assert booking.status == "confirmed"
    assert event.available_seats == 48


@pytest.mark.django_db
def test_admin_can_add_event_seats():
    admin = User.objects.create_superuser(
        username="seat_admin",
        email="admin@example.com",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT501",
        name="Tech Conference",
        venue="Kochi",
        category="Technology",
        available_seats=20,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    client = APIClient()
    client.force_authenticate(user=admin)

    response = client.post(
        f"/api/events/{event.id}/add-seats/",
        {"seats": 10},
        format="json"
    )

    assert response.status_code == 200

    event.refresh_from_db()
    assert event.available_seats == 30


@pytest.mark.django_db
def test_normal_user_cannot_add_event_seats():
    user = User.objects.create_user(
        username="regular_user",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT502",
        name="Tech Workshop",
        venue="Kochi",
        category="Technology",
        available_seats=20,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        f"/api/events/{event.id}/add-seats/",
        {"seats": 10},
        format="json"
    )

    assert response.status_code == 403

    event.refresh_from_db()
    assert event.available_seats == 20


@pytest.mark.django_db
def test_user_cannot_cancel_booking_twice():
    user = User.objects.create_user(
        username="double_cancel_user",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT601",
        name="Python Conference",
        venue="Kochi",
        category="Technology",
        available_seats=48,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    booking = Booking.objects.create(
        user=user,
        event=event,
        tickets=2,
        unit_price_at_booking=Decimal("500.00"),
        total_price=Decimal("1000.00")
    )

    client = APIClient()
    client.force_authenticate(user=user)

    # First cancellation
    first_response = client.post(
        f"/api/bookings/{booking.id}/cancel/"
    )

    assert first_response.status_code == 200

    # Second cancellation
    second_response = client.post(
        f"/api/bookings/{booking.id}/cancel/"
    )

    assert second_response.status_code == 400

    booking.refresh_from_db()
    event.refresh_from_db()

    assert booking.status == "cancelled"

    # Seats must be restored only once
    assert event.available_seats == 50


@pytest.mark.django_db
def test_admin_cannot_add_zero_seats():
    admin = User.objects.create_superuser(
        username="admin_zero",
        email="zero@example.com",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT602",
        name="Tech Event",
        venue="Kochi",
        category="Technology",
        available_seats=20,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    client = APIClient()
    client.force_authenticate(user=admin)

    response = client.post(
        f"/api/events/{event.id}/add-seats/",
        {"seats": 0},
        format="json"
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 20


@pytest.mark.django_db
def test_admin_cannot_add_negative_seats():
    admin = User.objects.create_superuser(
        username="admin_negative",
        email="negative@example.com",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT603",
        name="Tech Event",
        venue="Kochi",
        category="Technology",
        available_seats=20,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    client = APIClient()
    client.force_authenticate(user=admin)

    response = client.post(
        f"/api/events/{event.id}/add-seats/",
        {"seats": -5},
        format="json"
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 20


@pytest.mark.django_db
def test_admin_cannot_add_seats_without_value():
    admin = User.objects.create_superuser(
        username="admin_missing",
        email="missing@example.com",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT604",
        name="Tech Event",
        venue="Kochi",
        category="Technology",
        available_seats=20,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    client = APIClient()
    client.force_authenticate(user=admin)

    response = client.post(
        f"/api/events/{event.id}/add-seats/",
        {},
        format="json"
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 20


@pytest.mark.django_db
def test_admin_cannot_add_decimal_seats():
    admin = User.objects.create_superuser(
        username="admin_decimal",
        email="decimal@example.com",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT605",
        name="Tech Event",
        venue="Kochi",
        category="Technology",
        available_seats=20,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    client = APIClient()
    client.force_authenticate(user=admin)

    response = client.post(
        f"/api/events/{event.id}/add-seats/",
        {"seats": 2.5},
        format="json"
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 20

@pytest.mark.django_db
def test_admin_cannot_add_non_numeric_seats():
    admin = User.objects.create_superuser(
        username="admin_text",
        email="text@example.com",
        password="StrongPassword123!"
    )

    event = Event.objects.create(
        event_code="EVT606",
        name="Tech Event",
        venue="Kochi",
        category="Technology",
        available_seats=20,
        date=timezone.now() + timedelta(days=30),
        ticket_price=Decimal("500.00")
    )

    client = APIClient()
    client.force_authenticate(user=admin)

    response = client.post(
        f"/api/events/{event.id}/add-seats/",
        {"seats": "ten"},
        format="json"
    )

    assert response.status_code == 400

    event.refresh_from_db()
    assert event.available_seats == 20

