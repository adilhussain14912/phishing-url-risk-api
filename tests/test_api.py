from fastapi.testclient import TestClient
from app.main import app

def test_health_endpoint():
    with TestClient(app) as client:
        res = client.get("/health")
        assert res.status_code == 200
        assert res.json()["model_loaded"] is True

def test_predict_safe_url():
    with TestClient(app) as client:
        res = client.post("/predict", json={"url": "https://github.com/fastapi/fastapi"})
        assert res.status_code == 200
        data = res.json()
        assert data["is_phishing"] is False
        assert data["verdict"] == "SAFE"

def test_predict_phishing_url():
    with TestClient(app) as client:
        res = client.post("/predict", json={"url": "http://192.168.1.50/login/verify-account"})
        assert res.status_code == 200
        data = res.json()
        assert data["is_phishing"] is True
        assert data["risk_score"] >= 0.5
