import re

import pytest
from jsonschema import validate

from tests.schemas import COMMENT_SCHEMA, USER_SCHEMA

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@pytest.mark.smoke
def test_get_all_users(client):
    response = client.get("/users")

    assert response.status_code == 200
    users = response.json()
    assert len(users) == 10
    for user in users:
        validate(instance=user, schema=USER_SCHEMA)


def test_user_ids_are_unique(client):
    users = client.get("/users").json()
    ids = [user["id"] for user in users]

    assert len(ids) == len(set(ids))


def test_all_user_emails_are_valid(client):
    users = client.get("/users").json()

    invalid = [user["email"] for user in users if not EMAIL_PATTERN.match(user["email"])]
    assert invalid == [], f"Invalid emails found: {invalid}"


def test_posts_of_a_user(client):
    response = client.get("/users/1/posts")

    assert response.status_code == 200
    posts = response.json()
    assert len(posts) == 10
    assert all(post["userId"] == 1 for post in posts)


def test_get_comments_of_a_post(client):
    response = client.get("/posts/1/comments")

    assert response.status_code == 200
    comments = response.json()
    assert len(comments) == 5
    for comment in comments:
        validate(instance=comment, schema=COMMENT_SCHEMA)
        assert comment["postId"] == 1
        assert EMAIL_PATTERN.match(comment["email"])


def test_nested_route_and_query_filter_give_same_comments(client):
    nested = client.get("/posts/1/comments").json()
    filtered = client.get("/comments", params={"postId": 1}).json()

    assert nested == filtered


def test_unknown_endpoint_returns_404(client):
    response = client.get("/this-endpoint-does-not-exist")

    assert response.status_code == 404
