
import pytest
import app
from unittest.mock import MagicMock

@pytest.fixture
def client():
    app.app.config["TESTING"] = True
    return app.app.test_client()

from unittest.mock import MagicMock

def test_home(client, monkeypatch):
    connection = MagicMock()
    cursor = MagicMock()

    connection.__enter__.return_value = connection
    connection.cursor.return_value.__enter__.return_value = cursor

    cursor.fetchone.return_value = (5,)

    monkeypatch.setattr(app, "get_connection", lambda: connection)

    response = client.get("/")

    assert response.status_code == 200
    assert response.json["total_visits"] == 5

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200

def test_page_not_found(client):
    response = client.get("/wrong")
    assert response.status_code == 404
