import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_admin_can_create_event():
    admin = User.objects.create_user(
        username="admin",
        password="StrongPassword123!",
        is_staff=True
    )

    client = APIClient()
    client.force_authenticate(user=admin)

    response = client.post(
        "/api/events/",
        {
            "event_code": "EVT001",
            "name": "Music Festival",
            "venue": "Kochi",
            "category": "Music",
            "available_seats": 100,
            "date": "2027-01-15T18:00:00+05:30",
            "ticket_price": "500.00"
        },
        format="json"
    )

    assert response.status_code == 201