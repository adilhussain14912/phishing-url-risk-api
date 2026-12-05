import gradio as gr
import uvicorn
from app.main import app as fastapi_app
from app.schemas import URLScanRequest
from app.main import predict_url

def scan_link(url: str):
    if not url or len(url.strip()) < 4:
        return "INVALID_INPUT", 0.0
    result = predict_url(URLScanRequest(url=url.strip()))
    return result.verdict, result.risk_score

demo = gr.Interface(
    fn=scan_link,
    inputs=gr.Textbox(label="URL to Scan", placeholder="http://secure-paypal-update.xyz/login"),
    outputs=[
        gr.Textbox(label="Verdict"),
        gr.Number(label="Phishing Risk Score (0.0 - 1.0)"),
    ],
    title="Phishing URL Risk Scoring API & Demo",
    description="Enter a URL to test the Scikit-learn Random Forest model, or visit /docs for the REST API Swagger UI.",
    examples=[
        ["https://github.com/fastapi/fastapi"],
        ["http://secure-paypal-update.xyz/login"],
        ["http://192.168.1.50/login/verify-account"],
    ],
)

app = gr.mount_gradio_app(fastapi_app, demo, path="/")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)
