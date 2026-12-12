import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_valid_registration_creates_user():
    client = APIClient()
    response=client.post(
        '/api/auth/register/',
        {
            "username":'testuser',
            "password":'StrongPassword123!'
        },
        format='json'

    )
    assert response.status_code==201
    assert User.objects.filter(username='testuser').exists()


@pytest.mark.django_db
def test_valid_duplicate_username_is_rejected():
    client=APIClient()
    payload={
            'username':'testuser',
            'password':'PasswordStrong324'
        }
        
    first_response=client.post('/api/auth/register/', payload, format='json')
    assert first_response.status_code == 201
    second_response=client.post('/api/auth/register/', payload, format='json')
    assert second_response.status_code==400 


@pytest.mark.django_db
def test_valid_massing_username_is_rejected():
    client=APIClient()
    response=client.post(
        '/api/auth/register',
        {
            'username':"",
            'password':"StrongPassword!"
        },
        format='json'
    )
    assert response.status_code==400

@pytest.mark.django_db
def test_valid_massing_username_is_rejected():
    client=APIClient()
    response=client.post(
        '/api/auth/register/',
        {
            'username':"",
            'password':"StrongPassword!"
        },
        format='json'
    )
    assert response.status_code==400

@pytest.mark.django_db
def test_valid_massing_password_is_rejected():
     client=APIClient()
     response=client.post(
     '/api/auth/register/',
            {
                'username':"testuser",
                'password':""
            },
            format='json'
        )
     assert response.status_code==400

@pytest.mark.django_db
def test_valid_weak_password_is_rejected():
     client=APIClient()
     response=client.post(
     '/api/auth/register/',
            {
                'username':"Testuser",
                'password':"Testuser123"
            },
            format='json'
        )
     assert response.status_code==400