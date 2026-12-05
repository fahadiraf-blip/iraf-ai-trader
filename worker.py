from app.main import app
from workers import asgi


@app.get("/", tags=["system"])
async def root():
    return {
        "service": "IRAF AI TRADER",
        "status": "ok",
        "mode": "paper-only"
    }


Default = asgi.entrypoint(app)
