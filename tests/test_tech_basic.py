import pytest
from fastapi.testclient import TestClient

class TestTechBasic:

    def test_health_check(self, client: TestClient):
        response = client.get("/health")
        assert response.status_code == 200
        assert "sistema_reparacion_pc" in response.json()["status"].lower()

    def test_root(self, client: TestClient):
        response = client.get("/")
        assert response.status_code == 200
        assert "Bienvenido" in response.json()["message"]
