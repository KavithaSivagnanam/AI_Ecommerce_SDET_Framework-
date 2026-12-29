from utils.api_client import APIClient


BASE_URL = "https://jsonplaceholder.typicode.com"

api = APIClient(BASE_URL)


def test_get_all_posts():

    response = api.get("/posts")

    assert response.status_code == 200

    posts = response.json()

    assert len(posts) == 100


def test_get_single_post():

    response = api.get("/posts/1")

    assert response.status_code == 200

    post = response.json()

    assert post["id"] == 1

    assert "title" in post

    assert "body" in post


def test_create_post():

    payload = {
        "title": "SDET Automation",
        "body": "Learning API testing with Python",
        "userId": 1
    }

    response = api.post("/posts", payload)

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "SDET Automation"
    assert data["userId"] == 1


def test_update_post():

    payload = {
        "id": 1,
        "title": "Updated SDET Post",
        "body": "Updated using API automation",
        "userId": 1
    }

    response = api.put("/posts/1", payload)

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Updated SDET Post"


def test_delete_post():

    response = api.delete("/posts/1")

    assert response.status_code == 200