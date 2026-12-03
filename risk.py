from dataclasses import dataclass

@dataclass(frozen=True)
class RiskDecision:
    approved: bool
    reason: str

def check_order(quantity: float, current_daily_pnl_usd: float,
                max_position_units: float, max_daily_loss_usd: float) -> RiskDecision:
    if quantity <= 0:
        return RiskDecision(False, "Quantity must be positive")
    if quantity > max_position_units:
        return RiskDecision(False, "Position exceeds configured maximum")
    if current_daily_pnl_usd <= -abs(max_daily_loss_usd):
        return RiskDecision(False, "Daily loss limit reached")
    return RiskDecision(True, "Paper risk checks passed")
