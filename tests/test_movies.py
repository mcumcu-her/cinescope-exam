import pytest
import requests
from cinescope_project.custom_requester.custom_requester import CustomRequester
from data.auth.register_data import get_register_payload

"""
def test_register_user(auth_api, test_user):
    response = auth_api.register_user(test_user)
    assert response.json()["email"] == test_user["email"]
    
def test_full_auth_flow_and_get_movies(auth_api, test_user):
    auth_api.register_user(test_user)

    login_data = {
        "email": test_user["email"],
        "password": test_user["password"]
    }

    response = auth_api.login_user(login_data)
    assert response.status_code == 200
    assert "accessToken" in response.json()

def test_access_protected_endpoint(requester, test_user):
    requester.send_request(
        "POST", "/register",
        expected_status=201,
        data= test_user
    )

    login_response = requester.send_request(
        "POST", "/login",
        expected_status=200,
        data={"email": unique_email, "password": password}
    )
    token = login_response.json()["accessToken"]

    requester.update_session_headers({"Authorization": f"Bearer {token}"})

    me_response = requester.send_request(
        "GET", 
        "/user/me", 
        expected_status=200
    )

    user_data = me_response.json()
    assert user_data["email"] == unique_email
def test_logout(auth_api, test_user):
    auth_api.register_user(test_user)
    login_data = {
    "email": test_user["email"],
    "password": test_user["password"]
    }
    login_response = auth_api.login_user(login_data)
    token = login_response.json()['accessToken']
    auth_api.update_session_headers({
    "Authorization": f"Bearer {token}"})
    logout_response = auth_api.logout_user(expected_status=(200, 201))
    assert logout_response.status_code in (200, 201)

def test_get_user_info(api_manager, authenticated_user):
    response = api_manager.user_api.get_user_info(authenticated_user["id"])
    response_data = response.json()
    assert response_data["email"] == authenticated_user["email"]
    assert response_data["id"] == authenticated_user["id"]
    
    """

def print_users(*names):
    for index, names in enumerate(names, start=1):
        print(f"{index}. {names}")
print_users("Alice", "Bob", "Carol")

def build_headers(**kwargs):
    return kwargs

headers = build_headers(
    content_type="application/json",
    authorization="Bearer token123",
    )
print(headers)