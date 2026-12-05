from pydantic import BaseModel, Field

class URLScanRequest(BaseModel):
    url: str = Field(..., min_length=4, max_length=2048, examples=["http://secure-paypal-update.xyz/login"])

class URLScanResponse(BaseModel):
    url: str
    is_phishing: bool
    risk_score: float = Field(..., description="Probability of phishing between 0.0 and 1.0")
    verdict: str
