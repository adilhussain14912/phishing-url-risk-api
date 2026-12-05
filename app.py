import gradio as gr
import spaces
from app.main import predict_url, health_check
from app.schemas import URLScanRequest, URLScanResponse

@spaces.GPU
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

demo.app.add_api_route("/health", health_check, methods=["GET"])
demo.app.add_api_route("/predict", predict_url, methods=["POST"], response_model=URLScanResponse)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
