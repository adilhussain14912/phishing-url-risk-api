from contextlib import asynccontextmanager
from pathlib import Path
import joblib
from fastapi import FastAPI, HTTPException
from app.features import extract_url_features
from app.schemas import URLScanRequest, URLScanResponse

MODEL_PATH = Path("model/phishing_model.joblib")
ml_models = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    if not MODEL_PATH.exists():
        raise RuntimeError(f"Model artifact not found at {MODEL_PATH}. Run 'python -m model.train' first.")
    ml_models["phishing_clf"] = joblib.load(MODEL_PATH)
    yield
    ml_models.clear()

app = FastAPI(
    title="Phishing URL Risk Scoring API",
    description="Real-time URL threat classification powered by Scikit-learn and FastAPI.",
    version="1.0.0",
    lifespan=lifespan,
)

@app.get("/health")
def health_check():
    return {"status": "healthy", "model_loaded": "phishing_clf" in ml_models}

@app.post("/predict", response_model=URLScanResponse)
def predict_url(payload: URLScanRequest):
    clf = ml_models.get("phishing_clf")
    if clf is None:
        raise HTTPException(status_code=503, detail="Model unavailable")

    features = [extract_url_features(payload.url)]
    phish_prob = float(clf.predict_proba(features)[0][1])
    is_phishing = phish_prob >= 0.5

    if phish_prob >= 0.8:
        verdict = "HIGH_RISK"
    elif phish_prob >= 0.5:
        verdict = "SUSPICIOUS"
    else:
        verdict = "SAFE"

    return URLScanResponse(
        url=payload.url,
        is_phishing=is_phishing,
        risk_score=round(phish_prob, 4),
        verdict=verdict,
    )
