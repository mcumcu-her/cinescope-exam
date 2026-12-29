from cinescope_project.clients.auth_api import AuthApi
from cinescope_project.clients.user_api import UserApi


class ApiManager:
    def __init__(self, session):
        self.session = session
        self.auth_api = AuthApi(session)
        self.user_api = UserApi(session)
        self.movies_api = None