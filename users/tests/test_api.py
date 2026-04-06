import pytest
from rest_framework.test import APIClient
from unittest.mock import patch


def test_get_users():
    client = APIClient()
    response = client.get('/api/users/')

    request = response.wsgi_request
    print(f"STATUS: {response.status_code}")
    print(f"REQUEST BODY: {request.body}")
    print(f"RESPONSE: {response.json()}")

    print(f"METHOD: {request.method}")
    print(f"URL: http://testserver{request.get_full_path()}")


    assert response.status_code == 200
    assert len(response.json()) == 2


def test_create_user():
    client = APIClient()
    body = {
        "name": "Edson",
        "last_name": "Ortiz",
        "email": "edson@gmail.com"
    }
    response = client.post('/api/users/', body, format='json')


    assert response.status_code == 201
    assert response.json()["name"] == "Edson"


def test_update_user_put():
    client = APIClient()

    body = {
        "name": "Updated Edson",
        "last_name": "Updated Ortiz",
        "email": "updated@gmail.com"
    }

    response = client.put('/api/users/1/', body, format='json')

    assert response.status_code == 200
    assert response.json()["name"] == "Updated Edson"



def test_partial_update_user_patch():
    client = APIClient()

    body = {
        "name": "Patched Edson"
    }

    response = client.patch('/api/users/1/', body, format='json')

    assert response.status_code == 200
    assert response.json()["name"] == "Patched Edson"



def test_delete_user():
    client = APIClient()

    response = client.delete('/api/users/1/')

    assert response.status_code == 204


def test_get_full():
    client = APIClient()
    response = client.get('/api/users/full/')

    assert response.status_code == 200
    assert response.json()["name"] == "Leanne Graham"
    assert response.json()["username"] == "Bret"
    assert response.json()["address"]["city"] == "Gwenborough"
    assert response.json()["company"]["name"] == "Romaguera-Crona"


@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_user_by_id(user_id):
    client = APIClient()
    response = client.get(f'/api/users/{user_id}/')

    assert response.status_code == 200

def get_user_full_name(user):
    return f"{user['name']} {user['last_name']}"


def test_get_user_full_name():
    user = {"name": "Edson", "last_name": "Ortiz"}
    assert get_user_full_name(user) == "Edson Ortiz"


def test_get_users_without_db():
    client = APIClient()

    with patch('users.views.get_users_service') as mock_service:
        mock_service.return_value = [
            {"id": 1, "name": "Edson"},
            {"id": 2, "name": "Maria"},
        ]

        response = client.get('/api/users/')

        assert response.status_code == 200
        assert len(response.json()) == 2
        assert response.json()[0]["name"] == "Edson"