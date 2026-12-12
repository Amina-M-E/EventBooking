from django.contrib.auth.models import User
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password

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