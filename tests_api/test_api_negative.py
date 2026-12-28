import requests


BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_non_existing_post():

    response = requests.get(
        f"{BASE_URL}/posts/9999"
    )

    assert response.status_code == 404


def test_get_invalid_post_id():

    response = requests.get(
        f"{BASE_URL}/posts/invalid"
    )

    assert response.status_code == 404


def test_get_non_existing_comment():

    response = requests.get(
        f"{BASE_URL}/comments/99999"
    )

    assert response.status_code == 404