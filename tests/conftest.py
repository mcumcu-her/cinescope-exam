import pytest
import requests
from cinescope_project.custom_requester.custom_requester import CustomRequester
from cinescope_project.config.base_urls import AUTH_BASE_URL
from cinescope_project.clients.auth_api import AuthApi
from data.auth.register_data import get_register_payload
from cinescope_project.clients.user_api import UserApi
from cinescope_project.clients.api_manager import ApiManager

@pytest.fixture(scope="session")
def session():
    session = requests.Session()
    yield session
    session.close()

@pytest.fixture
def test_user():
    return get_register_payload()

@pytest.fixture
def requester():
    session = requests.Session()
    return CustomRequester(session=session, base_url="https://auth.dev-cinescope.coconutqa.ru")

@pytest.fixture(scope="session")
def custom_requester(session):
    return CustomRequester(session=session, base_url=AUTH_BASE_URL)

@pytest.fixture(scope="session")
def api_manager(session):
    return ApiManager(session)

@pytest.fixture(scope="function")
def registered_user(api_manager, test_user):
    response = api_manager.auth_api.register_user(test_user).json()
    test_user["id"] = response["id"]
    return test_user

@pytest.fixture(scope="function")
def authenticated_user(api_manager, registered_user):
    email = registered_user["email"]
    password = registered_user["password"]
    api_manager.auth_api.authenticate((email, password))
    return registered_user