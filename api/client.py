"""Small wrapper around requests so tests don't repeat the base URL, headers and timeout."""
import requests


class ApiClient:
    def __init__(self, base_url, timeout=10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json; charset=UTF-8",
            "Accept": "application/json",
            "User-Agent": "api-testing-pytest",
        })

    def _url(self, path):
        return f"{self.base_url}/{path.lstrip('/')}"

    def get(self, path, params=None):
        return self.session.get(self._url(path), params=params, timeout=self.timeout)

    def post(self, path, json=None):
        return self.session.post(self._url(path), json=json, timeout=self.timeout)

    def put(self, path, json=None):
        return self.session.put(self._url(path), json=json, timeout=self.timeout)

    def patch(self, path, json=None):
        return self.session.patch(self._url(path), json=json, timeout=self.timeout)

    def delete(self, path):
        return self.session.delete(self._url(path), timeout=self.timeout)

    def close(self):
        self.session.close()
