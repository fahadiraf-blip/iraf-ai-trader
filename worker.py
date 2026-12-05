from fastapi import FastAPI
from workers import asgi

app = FastAPI(title="IRAF AI TRADER Test", version="0.1.0")

@app.get("/")
async def root():
    return {
        "service": "iraf-ai-trader-test",
        "status": "ok",
        "mode": "paper-only"
    }

@app.get("/health")
async def health():
    return {
        "ok": True,
        "service": "iraf-ai-trader-test",
        "mode": "paper-only"
    }

Default = asgi.entrypoint(app)
