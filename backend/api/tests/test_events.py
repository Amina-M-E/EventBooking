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

@pytest.mark.django_db
def test_authenticated_user_cannot_create_event():
    user=User.objects.create_user(
                username="admin",
                password="StrongPassword123!",
                is_staff=False
    )

    client=APIClient()
    
    client.force_authenticate(user=user)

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
    assert response.status_code==403

@pytest.mark.django_db
def test_unauthenticated_user_cannot_create_event():
    user=User.objects.create_user(
        username='admin',
        password='Strongpassword123!',
        is_staff=False
    )

    client=APIClient()
    response=client.post(
        '/api/events/',
        {
            "event_code": "EVT001",
                            "name": "Music Festival",
                            "venue": "Kochi",
                            "category": "Music",
                            "available_seats": 100,
                            "date": "2027-01-15T18:00:00+05:30",
                            "ticket_price": "500.00"

        },
        format='json'
    )
    assert response.status_code==401


@pytest.mark.django_db
def test_existing_event_code_rejected():
    admin=User.objects.create_user(
        username='admin',
        password='StrongPassword123!',
        is_staff=True
    )
    client=APIClient()
    client.force_authenticate(user=admin)
    response=client.post(
        '/api/events/',
        {
            "event_code": "EVT001",
            "name": "Music Festival",
            "venue": "Kochi",
            "category": "Music",
            "available_seats": 100,
            "date": "2027-01-15T18:00:00+05:30",
            "ticket_price": "500.00"

        },
        format='json'
    )
    assert response.status_code==201
    responses=client.post(
         '/api/events/',
                {
                    "event_code": "EVT001",
                    "name": "New Year Festival",
                    "venue": "Kochi",
                    "category": "Music",
                    "available_seats": 200,
                    "date": "2027-01-15T18:00:00+05:30",
                    "ticket_price": "1500.00"

    
    },format='json'
    )
    assert responses.status_code==400



