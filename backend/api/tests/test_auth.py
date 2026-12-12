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
def test_missing_username_is_rejected():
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
def test_missing_password_is_rejected():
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
def test_weak_password_is_rejected():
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

@pytest.mark.django_db
def test_password_is_hashed():
    client = APIClient()
    raw_password = 'StrongPassword123!'
    client.post(
        '/api/auth/register/',
        {
            'username': 'testuser',
            'password': raw_password
        },
        format='json'
    )

    user = User.objects.get(username='testuser')
    assert user.password != raw_password
    assert user.check_password(raw_password)

@pytest.mark.django_db
def test_password_is_not_exposed():
    client = APIClient()
    response = client.post(
        '/api/auth/register/',
        {
            'username': 'testuser',
            'password': 'StrongPassword123!'
        },
        format='json'
    )

    assert response.status_code == 201
    assert 'password' not in response.data

@pytest.mark.django_db
def test_newuser_is_not_admin():
    client = APIClient()
    response=client.post(
        '/api/auth/register/',
        {
            'username': 'testuser',
            'password': 'StrongPassword123!'
        },
        format='json'
    )

    assert response.status_code == 201
    
    user = User.objects.get(username='testuser')
    assert user.is_staff is False
    assert user.is_superuser is False

       



#login test cases
@pytest.mark.django_db
def test_valid_login_returns_tokens():
    client = APIClient()

    User.objects.create_user(
        username="loginuser",
        password="StrongPassword123!"
    )

    response = client.post(
        "/api/auth/login/",
        {
            "username": "loginuser",
            "password": "StrongPassword123!"
        },
        format="json"
    )

    assert response.status_code == 200
    assert "access" in response.data
    assert "refresh" in response.data


@pytest.mark.django_db
def test_incorrect_password_is_rejected():
    client = APIClient()

    User.objects.create_user(
        username="loginuser",
        password="StrongPassword13!"
    )

    response = client.post(
        "/api/auth/login/",
        {
            "username": "loginuser",
            "password": "StrongPassword123!"
        },
        format="json"
    )

    assert response.status_code == 401


@pytest.mark.django_db
def test_invalid_username_is_rejected():
    client = APIClient()

    User.objects.create_user(
        username="loginuser",
        password="StrongPassword123!"
    )

    response = client.post(
        "/api/auth/login/",
        {
            "username": "user",
            "password": "StrongPassword123!"
        },
        format="json"
    )

    assert response.status_code == 401

    
@pytest.mark.django_db
def test_login_missing_username_is_rejected():
    client = APIClient()

    User.objects.create_user(
        username="loginuser",
        password="StrongPassword123!"
    )

    response = client.post(
        "/api/auth/login/",
        {
            "username": "",
            "password": "StrongPassword123!"
        },
        format="json"
    )

    assert response.status_code == 400

@pytest.mark.django_db
def test_login_missing_password_is_rejected():
    client = APIClient()

    User.objects.create_user(
        username="loginuser",
        password="StrongPassword123!"
    )

    response = client.post(
        "/api/auth/login/",
        {
            "username": "loginuser",
            "password": ""
        },
        format="json"
    )

    assert response.status_code == 400

@pytest.mark.django_db
def test_empty_credentials_is_rejected():
    client = APIClient()

    User.objects.create_user(
        username="loginuser",
        password="StrongPassword123!"
    )

    response = client.post(
        "/api/auth/login/",
        {
            "username": "",
            "password": ""
        },
        format="json"
    )

    assert response.status_code == 400


from rest_framework_simplejwt.tokens import AccessToken, RefreshToken, TokenError

@pytest.mark.django_db
def test_login_valid_access_token_is_accepted():
    client = APIClient()
    user = User.objects.create_user(
        username="loginuser",
        password="StrongPassword123!"
    )

    login_response = client.post(
        "/api/auth/login/",
        {
            "username": "loginuser",
            "password": "StrongPassword123!"
        },
        format="json"
    )
    assert login_response.status_code == 200

    # Decode and verify the token's signature, expiration, and user_id
    access_token = AccessToken(login_response.data["access"])
    assert access_token["user_id"] == str(user.id)

@pytest.mark.django_db
def test_invalid_access_token_is_rejected():
    client = APIClient()

    client.credentials(
        HTTP_AUTHORIZATION="Bearer invalid.token.value"
    )

    response = client.get("/api/test/protected/")

    assert response.status_code == 401

def test_missing_access_token_is_rejected():
    client = APIClient()

    response = client.get("/api/test/protected/")

    assert response.status_code == 401


@pytest.mark.django_db
def test_valid_refresh_token_accepted():
    client=APIClient()
    user=User.objects.create_user(
        username='testuser',
        password='StrongPassword123!'
    )
    response=client.post(
         '/api/auth/login/',
         {
            'username':'testuser',
             'password':'StrongPassword123!'
        },
        format='json'
    )

    assert response.status_code==200
    refresh_token=RefreshToken(response.data['refresh'])
    assert refresh_token["user_id"]==str(user.id)

@pytest.mark.django_db
def test_invalid_refresh_token_is_rejected():
    client = APIClient()

    response = client.post(
        "/api/auth/refresh/",
        {"refresh": "invalid.token.value"},
        format="json"
    )

    assert response.status_code == 401

@pytest.mark.django_db
def test_valid_refresh_returns_new_access_token():
    client = APIClient()

    User.objects.create_user(
        username="testuser",
        password="StrongPassword123!"
    )

    login = client.post(
        "/api/auth/login/",
        {
            "username": "testuser",
            "password": "StrongPassword123!"
        },
        format="json"
    )

    response = client.post(
        "/api/auth/refresh/",
        {"refresh": login.data["refresh"]},
        format="json"
    )

    assert response.status_code == 200
    assert "access" in response.data
    
    
