---
title: Phishing URL Risk Scoring API
emoji: 🛡️
colorFrom: blue
colorTo: red
sdk: gradio
python_version: "3.12"
app_file: app.py
pinned: false
---
# Phishing URL Risk Scoring API

A containerized machine learning microservice that evaluates URLs in real time to detect phishing patterns and return a structured risk score.

## Architecture
- **API Layer:** FastAPI + Pydantic v2 for strict request/response schema validation and auto-generated OpenAPI/Swagger documentation.
- **Feature Engineering (`app/features.py`):** Extracts structural and lexical URL signals (length, subdomain depth, hyphen/symbol obfuscation, HTTPS usage, raw IP detection, and high-risk keywords) shared across training and inference to prevent training-serving skew.
- **ML Model (`model/train.py`):** Scikit-learn `RandomForestClassifier` serialized with `joblib` and loaded once via FastAPI's `lifespan` context manager.
- **Testing & Containerization:** Automated `pytest` suite (`tests/test_api.py`) and production `Dockerfile`.

## Quickstart (Local)
```bash
git clone https://github.com/adilhussain14912/phishing-url-risk-api.git
cd phishing-url-risk-api
python -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m model.train
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/docs` to test endpoints interactively.

## Example Request & Response
**Request (`POST /predict`):**
```json
{
  "url": "http://secure-paypal-update.xyz/login"
}
```

**Response (`200 OK`):**
```json
{
  "url": "http://secure-paypal-update.xyz/login",
  "is_phishing": true,
  "risk_score": 0.78,
  "verdict": "SUSPICIOUS"
}
```

## Running Tests
```bash
pytest -v
```
