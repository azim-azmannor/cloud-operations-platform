from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.main import app


client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Cloud Operations Platform API"
    }


def test_liveness():
    response = client.get("/api/v1/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["service"] == "cloud-operations-api"
    assert data["version"] == app.version


def test_readiness_database_available():
    with patch("app.main.engine.connect") as mock_connect:
        connection = mock_connect.return_value.__enter__.return_value

        response = client.get("/api/v1/ready")

        assert response.status_code == 200

        assert response.json() == {
            "status": "ready",
            "database": "connected"
        }

        connection.execute.assert_called_once()


def test_readiness_database_unavailable():
    with patch("app.main.engine.connect") as mock_connect:
        mock_connect.side_effect = OperationalError(
            None,
            None,
            Exception("Database unavailable")
        )

        response = client.get("/api/v1/ready")

        assert response.status_code == 503

        assert response.json() == {
            "status": "not_ready",
            "database": "unavailable"
        }


def test_liveness_independent_of_database():
    with patch("app.main.engine.connect") as mock_connect:
        mock_connect.side_effect = OperationalError(
            None,
            None,
            Exception("Database unavailable")
        )

        response = client.get("/api/v1/health")

        assert response.status_code == 200
        assert response.json()["status"] == "healthy"

        mock_connect.assert_not_called()