from api.base_api import BaseApi


class AuthApi(BaseApi):
    REGISTER_ENDPOINT = "api/register"
    LOGIN_ENDPOINT = "api/login"

    def register_new_user(self, email, password, username):
        data = {"email": email, "password": password, "username": username}
        return self.post(self.REGISTER_ENDPOINT, json=data)

    def login_user(self, email, password):
        data = {"email": email, "password": password}
        return self.post(self.LOGIN_ENDPOINT, json=data)
