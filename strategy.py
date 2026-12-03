from dataclasses import dataclass
from app.engine.indicators import sma

@dataclass(frozen=True)
class Signal:
    action: str  # buy, sell, hold
    reason: str

def moving_average_baseline(closes: list[float], fast: int = 10, slow: int = 30) -> Signal:
    """Educational baseline only. Requires ordered, validated close prices."""
    fast_value = sma(closes, fast)
    slow_value = sma(closes, slow)
    if fast_value is None or slow_value is None:
        return Signal("hold", "Not enough observations")
    if fast_value > slow_value:
        return Signal("buy", "Fast SMA is above slow SMA")
    if fast_value < slow_value:
        return Signal("sell", "Fast SMA is below slow SMA")
    return Signal("hold", "Moving averages are equal")
