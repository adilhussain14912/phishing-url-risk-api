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
