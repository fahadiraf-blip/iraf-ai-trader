from pydantic import BaseModel
from typing import Literal

class PortfolioResponse(BaseModel):
    account_mode: Literal["paper"]
    starting_balance_usd: float
    cash_usd: float
    equity_usd: float
    open_positions: int
    note: str

class TradeResponse(BaseModel):
    id: str
    symbol: str
    side: Literal["buy", "sell"]
    quantity: float
    entry_price: float
    status: Literal["open", "closed"]
