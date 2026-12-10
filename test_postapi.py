import requests

BASE = "https://jsonplaceholder.typicode.com"

def test_create_post_returns_201():
    body = {"title": "My first API test", "body": "Created by pytest", "userId": 1}
    r = requests.post(f"{BASE}/posts", json=body)
    assert r.status_code == 201

def test_create_post_echoes_title():
    body = {"title": "hello", "body": "world", "userId": 1}
    r = requests.post(f"{BASE}/posts", json=body)
    assert r.json()["title"] == "hello"
    assert "id" in r.json()

def test_update_post_put():
    body = {"id": 1, "title": "new", "body": "new body", "userId": 1}
    r = requests.put(f"{BASE}/posts/1", json=body)
    assert r.status_code == 200

def test_update_post_patch():
    r = requests.patch(f"{BASE}/posts/1", json={"title": "patched"})
    assert r.status_code == 200
    assert r.json()["title"] == "patched"

def test_delete_post():
    r = requests.delete(f"{BASE}/posts/1")
    assert r.status_code == 200