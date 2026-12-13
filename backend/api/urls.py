from django.urls import path
from .views import MyBookingsView
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .views import EventListCreateView, EventSearchView, EventDetailView
from .views import BookingCreateView
from .views import CancelBookingView
from .views import AddEventSeatsView

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def protected_test_view(request):
    return Response({"message": "Authenticated successfully"})
urlpatterns = [
      
      #path("register", views.register, name="register" ),
      path("test/protected/", protected_test_view),
      path('events/', EventListCreateView.as_view(), name='event-create'),
      path("events/search/", EventSearchView.as_view(), name="event-search"),
      path("events/<int:pk>/",  EventDetailView.as_view(), name='event-update'),
      path(
        "events/<int:pk>/book/",
        BookingCreateView.as_view(),
        name="book-event"
    ),
     path(
    "bookings/me/",
    MyBookingsView.as_view(),
    name="my-bookings"
    
),
path(
    "bookings/<int:pk>/cancel/",
    CancelBookingView.as_view(),
    name="cancel-booking"
),
path(
    "events/<int:pk>/add-seats/",
    AddEventSeatsView.as_view(),
    name="add-event-seats"
),
]
