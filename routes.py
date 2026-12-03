from fastapi import APIRouter
from app.core.config import settings
from app.schemas.paper import PortfolioResponse, TradeResponse

router = APIRouter()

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
