import pytest
from fastapi.testclient import TestClient

class TestTechEndpoints:

    def test_crear_diagnostico(self, client: TestClient, tech_diagnostico_data):
        response = client.post("/tech_diagnostico/", json=tech_diagnostico_data)
        assert response.status_code == 201
        data = response.json()
        assert data["id"] is not None
        assert data["descripcion"] == tech_diagnostico_data["descripcion"]

    def test_leer_diagnostico(self, client: TestClient, tech_diagnostico_data):
        create = client.post("/tech_diagnostico/", json=tech_diagnostico_data)
        diag_id = create.json()["id"]
        response = client.get(f"/tech_diagnostico/{diag_id}")
        assert response.status_code == 200
        assert response.json()["id"] == diag_id

    def test_listar_diagnosticos(self, client: TestClient, tech_diagnostico_data):
        client.post("/tech_diagnostico/", json=tech_diagnostico_data)
        response = client.get("/tech_diagnostico/")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    def test_actualizar_diagnostico(self, client: TestClient, tech_diagnostico_data):
        create = client.post("/tech_diagnostico/", json=tech_diagnostico_data)
        diag_id = create.json()["id"]
        update_data = tech_diagnostico_data.copy()
        update_data["descripcion"] = "Reparación de disco duro"
        response = client.put(f"/tech_diagnostico/{diag_id}", json=update_data)
        assert response.status_code == 200
        assert response.json()["descripcion"] == "Reparación de disco duro"

    def test_eliminar_diagnostico(self, client: TestClient, tech_diagnostico_data):
        create = client.post("/tech_diagnostico/", json=tech_diagnostico_data)
        diag_id = create.json()["id"]
        response = client.delete(f"/tech_diagnostico/{diag_id}")
        assert response.status_code == 200
        assert "eliminado" in response.json()["message"].lower()
