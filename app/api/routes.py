
from fastapi import APIRouter, Request, HTTPException
from app.core.config import settings
from app.schemas.paper import PortfolioResponse, TradeResponse

router = APIRouter()


# Safe D1 connectivity check: read-only, no data is written.
@router.get("/system/db-check", tags=["system"])
async def db_check(request: Request):
    env = request.scope.get("env")

    if env is None:
        raise HTTPException(
            status_code=503,
            detail="Worker environment is unavailable"
        )

    try:
        await env.DB.prepare("SELECT 1 AS ok").run()
        return {
            "ok": True,
            "database": "connected",
            "mode": "read-only"
        }
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="D1 database connection failed"
        )


# In v0.1 this is an in-memory empty paper ledger.
# Persistence and reproducible trade accounting are the next implementation milestone.
@router.get("/status")
def status():
    return {
        "project": "IRAF AI TRADER",
        "version": "0.1.0",
        "market": "XAU/USD",
        "mode": "paper-only",
        "live_trading_enabled": False,
        "database_configured": bool(settings.database_url),
    }


@router.get("/paper/portfolio", response_model=PortfolioResponse)
def paper_portfolio():
    return PortfolioResponse(
        account_mode="paper",
        starting_balance_usd=1000.0,
        cash_usd=1000.0,
        equity_usd=1000.0,
        open_positions=0,
        note="Demo placeholder only; not a real account balance."
    )


@router.get("/paper/trades", response_model=list[TradeResponse])
def paper_trades():
    return []
