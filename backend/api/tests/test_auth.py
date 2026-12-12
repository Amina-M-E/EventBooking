import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_valid_registration_creates_user():
    client = APIClient()
    response=client.post(
        'api/auth/register',
        {
            "username":'testuser',
            "password":'StrongPassword123!'
        },
        format='json'

    )
    assert response.status_code==201
    assert User.ojects.filter(username='testuser').exists()
    
        