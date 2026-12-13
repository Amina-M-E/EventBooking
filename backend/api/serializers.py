from django.contrib.auth.models import User
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import Event, Booking
from django.utils import timezone

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["id","username","password"]
        extra_kwargs={"password": {"write_only":True}}

    def create(self,validated_data):
        user = User.objects.create_user(**validated_data)
        return user
    def validate_password(self, value):
            # Runs all validators in settings.AUTH_PASSWORD_VALIDATORS
            # (including similarity to username, min length, common passwords, numeric-only)
            user = User(username=self.initial_data.get("username", ""))
            validate_password(value, user=user)
            return value

class EventSerializer(serializers.ModelSerializer):
     class Meta:
          model=Event
          fields='__all__'

     def validate_date(self, value):
        if value <= timezone.now():
            raise serializers.ValidationError(
                "Event date must be in the future."
            )
        return value

class BookingSerializer(serializers.ModelSerializer):
     event_name=serializers.ReadOnlyField(source='event.name')
     class Meta:
          model=Booking
          fields=[
               'id',
               'tickets',
               'unit_price_at_booking',
               'total_price',
               'booked_at',
               'status',
               'event',
               'event_name'
          ]
          read_only_fields=['id','unit_price_at_booking','total_price','booked_at', 'status','event']
