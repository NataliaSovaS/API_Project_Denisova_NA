import requests


class BaseApi:
    BASE_URL = "http://185.240.103.201:8000/"

    def get(self, endpoint, **kwargs):
        return requests.get(f"{self.BASE_URL}{endpoint}", **kwargs)

    def post(self, endpoint, json=None, **kwargs):
        return requests.post(f"{self.BASE_URL}{endpoint}", json=json, **kwargs)

    def delete(self, endpoint, id_notes, **kwargs):
        return requests.delete(f"{self.BASE_URL}{endpoint}/{id_notes}", **kwargs)
