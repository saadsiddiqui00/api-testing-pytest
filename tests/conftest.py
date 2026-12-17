import os

import pytest

from api.client import ApiClient

BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")


@pytest.fixture(scope="session")
def client():
    api = ApiClient(BASE_URL)
    yield api
    api.close()


@pytest.fixture
def new_post():
    return {
        "title": "Testing the posts endpoint",
        "body": "This post was created by an automated API test.",
        "userId": 1,
    }
