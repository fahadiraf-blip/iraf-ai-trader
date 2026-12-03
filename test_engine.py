from app.engine.indicators import sma
from app.engine.strategy import moving_average_baseline
from app.engine.risk import check_order

def test_sma():
    assert sma([1, 2, 3], 2) == 2.5

def test_strategy_waits_for_data():
    assert moving_average_baseline([1, 2, 3], 2, 4).action == "hold"

def test_risk_blocks_oversized_order():
    result = check_order(2, 0, 1, 10)
    assert result.approved is False
