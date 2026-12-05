# Phishing URL Risk Scoring API & Live Interactive Demo

A machine learning threat-scoring service powered by a **Scikit-learn Random Forest** classifier and **FastAPI**, paired with an interactive browser-based scanner hosted live on **GitHub Pages**.

- **Try the Live Scanner (No Setup Required):** [https://adilhussain14912.github.io/phishing-url-risk-api/](https://adilhussain14912.github.io/phishing-url-risk-api/)
- **Source Code & REST API:** [https://github.com/adilhussain14912/phishing-url-risk-api](https://github.com/adilhussain14912/phishing-url-risk-api)

---

## How to Use the Live GitHub Pages Demo (For Evaluators & Reviewers)

The trained Random Forest decision trees are exported to `docs/phishing_model.json` and paired with an identical JavaScript lexical feature extractor in `docs/index.html`. Evaluators can test the model directly in any web browser with no account sign-in, backend spin-up delay, or API rate limits:

1. Open **[https://adilhussain14912.github.io/phishing-url-risk-api/](https://adilhussain14912.github.io/phishing-url-risk-api/)**.
2. Paste any URL into the input box (or click one of the preset example chips) and select **Scan URL**.
3. Inspect the returned JSON payload (`url`, `is_phishing`, `risk_score`, and `verdict`).

### Sample URLs to Test Across Risk Levels

| Risk Tier | Sample URL | Triggered Lexical Features |
| :--- | :--- | :--- |
| **`SAFE`** | `https://python.org/docs` | HTTPS enabled, short URL, no suspicious keywords, no IP host |
| **`SAFE`** | `https://docs.google.com/document/d/overview` | HTTPS enabled, standard subdomain structure, clean path |
| **`SUSPICIOUS` / `HIGH_RISK`** | `https://secure-account-update.support-portal.net/login/verify` | Multiple hyphens (`-`) and phishing keywords (`secure`, `account`, `update`, `login`, `verify`) |
| **`HIGH_RISK`** | `http://192.168.1.50/login/verify-account` | Unencrypted `http://`, raw IPv4 host, keyword matches (`login`, `verify`, `account`) |
| **`HIGH_RISK`** | `http://paypal.com@secure-banking-account-update-verify.free-login.xyz/auth/verify/account/login/session-confirm` | `@` redirection obfuscation, unencrypted `http://`, hyphenated domain spoofing, all 7 suspicious keywords |

---

## How the Model & Feature Extraction Work

Both the Python backend (`app/features.py`) and the GitHub Pages client (`docs/index.html`) extract 8 lexical features from each URL before passing the vector to the Random Forest classifier:

1. Total URL character length
2. Hostname dot (`.`) count
3. Hyphen (`-`) count
4. At-symbol (`@`) count
5. HTTPS protocol flag (`1.0` if `https`, else `0.0`)
6. Raw IPv4 address detection (`1.0` if hostname is an IPv4 address, else `0.0`)
7. High-risk keyword hit count (`login`, `verify`, `secure`, `account`, `update`, `banking`, `free`)
8. URL path length

Risk probabilities are mapped to three severity tiers:
- **`SAFE`:** `risk_score < 0.50`
- **`SUSPICIOUS`:** `0.50 <= risk_score < 0.80`
- **`HIGH_RISK`:** `risk_score >= 0.80`

---

## Project Structure

```text
phishing-detector-api/
├── app/
│   ├── __init__.py
│   ├── features.py          # Lexical URL feature engineering
│   ├── main.py              # FastAPI application & endpoints
│   └── schemas.py           # Pydantic request/response models
├── docs/
│   ├── index.html           # GitHub Pages interactive scanner UI
│   └── phishing_model.json  # Exported Random Forest trees for client-side inference
├── model/
│   ├── train.py             # Dataset generator & Random Forest training script
│   └── phishing_model.joblib
├── tests/
│   └── test_api.py          # Pytest endpoint & schema test suite
├── Dockerfile
├── requirements.txt
└── README.md
How to Run the FastAPI Backend Locally
1. Clone & Create a Virtual Environment
Bash
git clone [https://github.com/adilhussain14912/phishing-url-risk-api.git](https://github.com/adilhussain14912/phishing-url-risk-api.git)
cd phishing-url-risk-api
python -m venv .venv
Activate the environment:

Windows (PowerShell): .\.venv\Scripts\Activate.ps1

macOS / Linux: source .venv/bin/activate

2. Install Dependencies
Bash
pip install -r requirements.txt
3. Retrain the Model (Optional)
A pre-trained model is already saved at model/phishing_model.joblib. To regenerate it:

Bash
python -m model.train
4. Launch the API Server
Bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
Interactive Swagger UI: http://127.0.0.1:8000/docs

Health Check: http://127.0.0.1:8000/health

5. Test POST /predict via cURL
Bash
curl -X POST "[http://127.0.0.1:8000/predict](http://127.0.0.1:8000/predict)" \
  -H "Content-Type: application/json" \
  -d '{"url": "[http://192.168.1.50/login/verify-account](http://192.168.1.50/login/verify-account)"}'
Run with Docker
Bash
docker build -t phishing-url-risk-api .
docker run -p 8000:8000 phishing-url-risk-api
Visit http://127.0.0.1:8000/docs once the container starts.

Run Automated Tests
Bash
pytest -v