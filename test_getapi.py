import requests

BASE = "https://jsonplaceholder.typicode.com"

def test_get_single_post():
    r = requests.get(f"{BASE}/posts/1")
    assert r.status_code == 200
    assert r.json()["id"] == 1

def test_get_all_posts():
    r = requests.get(f"{BASE}/posts")
    assert r.status_code == 200
    assert len(r.json()) == 100

def test_filter_posts_by_user():
    r = requests.get(f"{BASE}/posts?userId=1")
    assert r.status_code == 200
    assert all(p["userId"] == 1 for p in r.json())

def test_get_user_has_valid_email():
    r = requests.get(f"{BASE}/users/1")
    assert "@" in r.json()["email"]

def test_missing_post_returns_404():
    r = requests.get(f"{BASE}/posts/9999")
    assert r.status_code == 404