import pytest
from jsonschema import validate

from tests.schemas import POST_SCHEMA


@pytest.mark.smoke
def test_get_all_posts_returns_100_posts(client):
    response = client.get("/posts")

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]
    posts = response.json()
    assert len(posts) == 100
    for post in posts:
        validate(instance=post, schema=POST_SCHEMA)


@pytest.mark.parametrize("post_id", [1, 50, 100])
def test_get_single_post(client, post_id):
    response = client.get(f"/posts/{post_id}")

    assert response.status_code == 200
    post = response.json()
    validate(instance=post, schema=POST_SCHEMA)
    assert post["id"] == post_id


@pytest.mark.parametrize("post_id", [0, 101, 9999])
def test_get_post_that_does_not_exist_returns_404(client, post_id):
    response = client.get(f"/posts/{post_id}")

    assert response.status_code == 404
    assert response.json() == {}


def test_filter_posts_by_user(client):
    response = client.get("/posts", params={"userId": 2})

    assert response.status_code == 200
    posts = response.json()
    assert len(posts) == 10
    assert all(post["userId"] == 2 for post in posts)


@pytest.mark.smoke
def test_create_post(client, new_post):
    response = client.post("/posts", json=new_post)

    assert response.status_code == 201
    created = response.json()
    assert created["title"] == new_post["title"]
    assert created["body"] == new_post["body"]
    assert created["userId"] == new_post["userId"]
    assert created["id"] == 101


def test_update_post_with_put(client):
    updated = {"id": 1, "title": "Updated title", "body": "Updated body", "userId": 1}
    response = client.put("/posts/1", json=updated)

    assert response.status_code == 200
    assert response.json() == updated


def test_update_only_title_with_patch(client):
    response = client.patch("/posts/1", json={"title": "Only the title changed"})

    assert response.status_code == 200
    post = response.json()
    assert post["title"] == "Only the title changed"
    # fields that were not sent must stay the same
    assert post["id"] == 1
    assert post["userId"] == 1
    assert post["body"]


def test_delete_post(client):
    response = client.delete("/posts/1")

    assert response.status_code == 200
    assert response.json() == {}


def test_response_time_is_under_two_seconds(client):
    response = client.get("/posts/1")

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2
