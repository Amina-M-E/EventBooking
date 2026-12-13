
from django.contrib.auth.models import User
from django.utils import timezone

from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAdminUser

from .models import Event
from .serializers import UserSerializer, EventSerializer


class CreateUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]


class EventListCreateView(generics.ListCreateAPIView):
    serializer_class = EventSerializer

    def get_queryset(self):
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

