from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics
from .serializers import UserSerializer,EventSerializer
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from django.utils import timezone
from .models import Event

# Create your views here.

class CreateUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class=UserSerializer
    permission_classes=[AllowAny]

class EventListCreateView(generics.ListCreateAPIView):
    serializer_class = EventSerializer

    def get_queryset(self):
        # 1. Start with the base list: all upcoming events, sorted soonest first
        queryset = Event.objects.filter(
            date__gte=timezone.now()
        ).order_by("date")

        # 2. Check if the URL included ?search=...
        search = self.request.query_params.get("search")

        # 3. Only narrow down the results if a search term was actually provided
        if search:
            queryset = queryset.filter(name__icontains=search)

        # 4. Hand the final queryset back to DRF to serialize into JSON
        return queryset

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAdminUser()]
        return [AllowAny()]

    