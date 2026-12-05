import re
from urllib.parse import urlparse

SUSPICIOUS_KEYWORDS = ("login", "verify", "secure", "account", "update", "banking", "free")

def extract_url_features(url: str) -> list[float]:
    parsed = urlparse(url if "://" in url else f"http://{url}")
    hostname = parsed.netloc.lower()
    path = parsed.path.lower()
    full = url.lower()

    has_ip = 1.0 if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", hostname.split(":")[0]) else 0.0
    keyword_hits = float(sum(1 for kw in SUSPICIOUS_KEYWORDS if kw in full))

    return [
        float(len(url)),
        float(hostname.count(".")),
        float(url.count("-")),
        float(url.count("@")),
        1.0 if parsed.scheme == "https" else 0.0,
        has_ip,
        keyword_hits,
        float(len(path)),
    ]
