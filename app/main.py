from pathlib import Path
import joblib
from fastapi import FastAPI,  HTTPException
from fastapi.responses import RedirectResponse
from app.features import extract_url_features
from app.schemas import URLScanRequest, URLScanResponse

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "model" / "phishing_model.joblib"

ml_models = {}

def get_model():
    if "phishing_clf" not in ml_models:
        if not MODEL_PATH.exists():
            raise RuntimeError(f"Model artifact not found at {MODEL_PATX}")
        ml_models["phishing_clf"] = joblib.load(MODEL_PATH)
    return ml_models["phishing_clf"]

app = FastAPI(
    title="Phishing URL Risk Scoring API",
    description="Real-time URL threat classification powered by Scikit-learn and FastAPI.",
    version="1.0.0",
)

@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

@app.get("/health")
def health_check():
    clf = get_model()
    return {"status": "healthy", "model_loaded": clf is not None}

@app.post("/predict", response_model=URLScanResponse)
def predict_url(payload: URLScanRequest):
    try:
        clf = get_model()
    except Exception as e:
        raise HTTPException(status_code=503, detail=str(e))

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
