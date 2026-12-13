import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from api.models import Event
from django.utils import timezone
from datetime import datetime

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


@pytest.mark.django_db
def test_users_can_view_events():
    Event.objects.create(
                            event_code= "EVT001",
                            name="New Year Festival",
                            venue="Kochi",
                            category= "Music",
                            available_seats= 200,
                            date= "2027-01-15T18:00:00+05:30",
                            ticket_price= "1500.00"
    )
    client=APIClient()
    user=User.objects.create_user(
        username='user',
        password='PasswordStrong123!'
    )
    client.force_authenticate(user=user)
    response = client.get("/api/events/")
    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]["name"] == "New Year Festival"

@pytest.mark.django_db
def test_past_events_are_not_displayed():
    Event.objects.create(
        event_code="EVT002",
        name="Old Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=100,
        date=timezone.make_aware(datetime(2025, 1, 15, 18, 0)),
        ticket_price="500.00"
    )

    client = APIClient()
    response = client.get("/api/events/")

    assert response.status_code == 200
    assert len(response.data) == 0


@pytest.mark.django_db
def test_search_events_by_name():
    Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )

    Event.objects.create(
        event_code="EVT102",
        name="Technology Conference",
        venue="Kochi",
        category="Technology",
        available_seats=100,
        date=timezone.make_aware(datetime(2027, 2, 15, 10, 0)),
        ticket_price="1000.00"
    )

    client = APIClient()
    response = client.get("/api/events/search/?name=Rock")

    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]["name"] == "Rock Music Festival"

@pytest.mark.django_db
def test_search_events_by_venue():
    Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )

    Event.objects.create(
        event_code="EVT102",
        name="Technology Conference",
        venue="Kochi",
        category="Technology",
        available_seats=100,
        date=timezone.make_aware(datetime(2027, 2, 15, 10, 0)),
        ticket_price="1000.00"
    )

    client = APIClient()
    response = client.get("/api/events/search/?venue=Kochi")

    assert response.status_code == 200
    assert len(response.data) == 2
    assert response.data[0]["name"] == "Rock Music Festival"



    

@pytest.mark.django_db
def test_search_events_by_category():
    Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )

    Event.objects.create(
        event_code="EVT102",
        name="Technology Conference",
        venue="Kochi",
        category="Technology",
        available_seats=100,
        date=timezone.make_aware(datetime(2027, 2, 15, 10, 0)),
        ticket_price="1000.00"
    )

    client = APIClient()
    response = client.get("/api/events/search/?category=Technology")

    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]["name"] == "Technology Conference"



@pytest.mark.django_db
def test_search_events_by_date_from():
    Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )

    Event.objects.create(
        event_code="EVT102",
        name="Technology Conference",
        venue="Kochi",
        category="Technology",
        available_seats=100,
        date=timezone.make_aware(datetime(2027, 2, 15, 10, 0)),
        ticket_price="1000.00"
    )

    client = APIClient()
    response = client.get("/api/events/search/?date_from=2027-01-01")

    assert response.status_code == 200
    assert len(response.data) == 2
    assert response.data[0]["name"] == "Rock Music Festival"


@pytest.mark.django_db
def test_search_events_by_date_to():
    Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )

    Event.objects.create(
        event_code="EVT102",
        name="Technology Conference",
        venue="Kochi",
        category="Technology",
        available_seats=100,
        date=timezone.make_aware(datetime(2027, 2, 15, 10, 0)),
        ticket_price="1000.00"
    )

    client = APIClient()
    response = client.get("/api/events/search/?date_to=2027-03-01")

    assert response.status_code == 200
    assert len(response.data) == 2
    assert response.data[0]["name"] == "Rock Music Festival"



@pytest.mark.django_db
def test_search_events_by_minimum_price():
    Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )

    Event.objects.create(
        event_code="EVT102",
        name="Technology Conference",
        venue="Kochi",
        category="Technology",
        available_seats=100,
        date=timezone.make_aware(datetime(2027, 2, 15, 10, 0)),
        ticket_price="1000.00"
    )

    client = APIClient()
    response = client.get("/api/events/search/?min_price=500")

    assert response.status_code == 200
    assert len(response.data) == 2
    assert response.data[0]["name"] == "Rock Music Festival"

@pytest.mark.django_db
def test_search_events_by_maximum_price():
    Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )

    Event.objects.create(
        event_code="EVT102",
        name="Technology Conference",
        venue="Kochi",
        category="Technology",
        available_seats=100,
        date=timezone.make_aware(datetime(2027, 2, 15, 10, 0)),
        ticket_price="1000.00"
    )

    client = APIClient()
    response = client.get("/api/events/search/?max_price=500")

    assert response.status_code == 200
    assert len(response.data) == 0
    
@pytest.mark.django_db
def test_search_events_by_combining_fields():
    Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )

    Event.objects.create(
        event_code="EVT102",
        name="Technology Conference",
        venue="Kochi",
        category="Technology",
        available_seats=100,
        date=timezone.make_aware(datetime(2027, 2, 15, 10, 0)),
        ticket_price="1000.00"
    )

    client = APIClient()
    response = client.get("/api/events/search/?category=Music&venue=Kochi&max_price=1500")

    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]["name"] == "Rock Music Festival"


    
@pytest.mark.django_db
def test_admin_can_update_events():
    event=Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )
    admin=User.objects.create_user(
        username='admin',
        password='StrongPassword123!',
        is_staff=True
    )

    client=APIClient()
    client.force_authenticate(user=admin)
    response=client.put(
        f'/api/events/{event.id}/',
            {'event_code':"EVT101",
                    'name':"Rock Music Festival",
                    'venue':"Kochi",
                    'category':"Music",
                    'available_seats':20,
                    'date':timezone.make_aware(datetime(2027, 1, 15, 18, 0)).isoformat(),
                    'ticket_price':"2500.00"}
                    ,format='json'
                
    )
    assert response.status_code==200
    event.refresh_from_db()
    assert event.available_seats == 20
    assert str(event.ticket_price) == "2500.00"

@pytest.mark.django_db
def test_user_cannot_update_events():
    event=Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )
    user=User.objects.create_user(
        username='normaluser',
        password='StrongPassword123!',
        is_staff=False
    )

    client=APIClient()
    client.force_authenticate(user=user)
    response=client.put(
        f'/api/events/{event.id}/',
            {'event_code':"EVT101",
                    'name':"Rock Music Festival",
                    'venue':"Kochi",
                    'category':"Music",
                    'available_seats':20,
                    'date':timezone.make_aware(datetime(2027, 1, 15, 18, 0)).isoformat(),
                    'ticket_price':"2500.00"}
                    ,format='json'
                
    )
    assert response.status_code==403


@pytest.mark.django_db
def test_admin_can_delete_event():
    event = Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )

    admin = User.objects.create_user(
        username="admin",
        password="StrongPassword123!",
        is_staff=True
    )

    client = APIClient()
    client.force_authenticate(user=admin)

    response = client.delete(f'/api/events/{event.id}/')

    assert response.status_code == 204
    assert not Event.objects.filter(id=event.id).exists()

@pytest.mark.django_db
def test_user_cannot_delete_event():
    event=Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )
    user=User.objects.create_user(
        username='normaluser',
        password='StrongPassword123!',
        is_staff=False
    )

    client=APIClient()
    client.force_authenticate(user=user)
    response=client.delete(
        f'/api/events/{event.id}/',
            
                
    )
    assert response.status_code==403

@pytest.mark.django_db
def test_unauthorised_user_cannot_delete_event():
    event=Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )
    user=User.objects.create_user(
        username='normaluser',
        password='StrongPassword123!',
        is_staff=False
    )

    client=APIClient()
    response=client.delete(
        f'/api/events/{event.id}/',
            
                
    )
    assert response.status_code==401


@pytest.mark.django_db
def test_unauthoriseduser_cannot_update_events():
    event=Event.objects.create(
        event_code="EVT101",
        name="Rock Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1500.00"
    )
    user=User.objects.create_user(
        username='normaluser',
        password='StrongPassword123!',
        is_staff=False
    )

    client=APIClient()
    
    response=client.put(
        f'/api/events/{event.id}/',
            {'event_code':"EVT101",
                    'name':"Rock Music Festival",
                    'venue':"Kochi",
                    'category':"Music",
                    'available_seats':20,
                    'date':timezone.make_aware(datetime(2027, 1, 15, 18, 0)).isoformat(),
                    'ticket_price':"2500.00"}
                    ,format='json'
                
    )
    assert response.status_code==401

@pytest.mark.django_db
def test_duplicate_event_code_rejected_during_update():
    event1 = Event.objects.create(
        event_code="EVT101",
        name="Music Festival",
        venue="Kochi",
        category="Music",
        available_seats=100,
        date=timezone.make_aware(datetime(2027, 1, 15, 18, 0)),
        ticket_price="1000.00"
    )

    event2 = Event.objects.create(
        event_code="EVT102",
        name="Tech Conference",
        venue="Kochi",
        category="Technology",
        available_seats=200,
        date=timezone.make_aware(datetime(2027, 2, 15, 18, 0)),
        ticket_price="1500.00"
    )

    admin = User.objects.create_user(
        username="admin",
        password="StrongPassword123!",
        is_staff=True
    )

    client = APIClient()
    client.force_authenticate(user=admin)

    response = client.put(
        f'/api/events/{event2.id}/',
        {
            "event_code": "EVT101",
            "name": "Updated Tech Conference",
            "venue": "Kochi",
            "category": "Technology",
            "available_seats": 200,
            "date": timezone.make_aware(
                datetime(2027, 2, 15, 18, 0)
            ).isoformat(),
            "ticket_price": "1500.00"
        },
        format="json"
    )

    assert response.status_code == 400