from fastapi.testclient import TestClient
from backend.app.main import create_app

def test_root_endpoint():
    client = TestClient(create_app())
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "WIFI SENTINEL AI"

def test_system_info_endpoint():
    client = TestClient(create_app())
    response = client.get("/api/v1/system/info")
    assert response.status_code == 200
    assert response.json()["application"] == "WIFI SENTINEL AI"
    assert "python" in response.json()
