from dataclasses import dataclass
from uuid import uuid4

@dataclass
class PaperFill:
    trade_id: str
    symbol: str
    side: str
    quantity: float
    price: float
    status: str = "filled"

class PaperBroker:
    """Simulation adapter. Caller must supply a real, validated price."""
    def execute(self, symbol: str, side: str, quantity: float, price: float) -> PaperFill:
        if side not in {"buy", "sell"}:
            raise ValueError("side must be buy or sell")
        if quantity <= 0 or price <= 0:
            raise ValueError("quantity and price must be positive")
        return PaperFill(str(uuid4()), symbol, side, quantity, price)
