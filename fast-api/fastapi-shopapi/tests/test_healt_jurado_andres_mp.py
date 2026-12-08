# tests/test_health.py
def test_health_check(client):
    response = client.get("/api/health/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "1.0"}


def test_debug_books_sample(client):
    response = client.get("/api/_debug/books-sample/")
    assert response.status_code == 200
    body = response.json()
    assert body["isbn"] == "978-0-13-235088-4"
    assert body["title"] == "Clean Code"
    assert body["is_available"] is True