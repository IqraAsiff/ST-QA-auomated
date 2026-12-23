import requests

BASE = "https://jsonplaceholder.typicode.com"


def test_get_post_one():
    r = requests.get(f"{BASE}/posts/1")
    assert r.status_code == 200


def test_create_post():
    data = {"title": "ci test", "body": "extra file", "userId": 1}
    r = requests.post(f"{BASE}/posts", json=data)
    assert r.status_code == 201
