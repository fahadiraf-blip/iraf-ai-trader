from fastapi import FastAPI
from app.api.routes import router
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Research and paper-trading foundation. Simulation only; no live orders.",
)
app.include_router(router, prefix="/api/v1")

@app.get("/health", tags=["system"])
def health():
    return {"ok": True, "service": "iraf-ai-trader", "mode": "paper-only"}
