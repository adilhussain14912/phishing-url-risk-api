import random
from pathlib import Path
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from app.features import extract_url_features

def generate_dataset(n_samples: int = 2000):
    random.seed(42)
    benign_domains = ["github.com", "python.org", "docs.google.com", "stackoverflow.com", "wikipedia.org", "aws.amazon.com"]
    phish_templates = [
        "http://{ip}/login/verify-account",
        "http://secure-{brand}-update.support-center.xyz/auth",
        "http://{brand}.com@malicious-redirect.net/banking",
        "https://free-{brand}-gift-claim-now.top/user/login",
    ]
    brands = ["paypal", "microsoft", "apple", "netflix", "chase", "binance"]

    urls, labels = [], []
    for _ in range(n_samples // 2):
        domain = random.choice(benign_domains)
        slug = random.choice(["", "/about", "/docs/v1/guide", "/search?q=python", "/blog/2026"])
        urls.append(f"https://{domain}{slug}")
        labels.append(0)

    for _ in range(n_samples // 2):
        tpl = random.choice(phish_templates)
        ip = f"{random.randint(11,220)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"
        urls.append(tpl.format(ip=ip, brand=random.choice(brands)))
        labels.append(1)

    X = [extract_url_features(u) for u in urls]
    return X, labels

if __name__ == "__main__":
    X, y = generate_dataset()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)

    print(classification_report(y_test, clf.predict(X_test)))

    output_path = Path("model/phishing_model.joblib")
    joblib.dump(clf, output_path)
    print(f"Saved model to {output_path}")
