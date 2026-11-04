
import numpy as np
import pandas as pd
import pytest

from src.quantlab.week1_analysis import calculate_metrics


def test_simple_returns():
    """Verify daily simple return calculation."""
    prices = pd.DataFrame({
        "SPY": [100.0, 105.0, 110.0],
        "QQQ": [200.0, 210.0, 220.0],
    })

    simple_returns, _, _ = calculate_metrics(prices)

    assert simple_returns["SPY"].iloc[0] == pytest.approx(0.05)
    assert simple_returns["QQQ"].iloc[0] == pytest.approx(0.05)


def test_log_returns():
    """Verify daily logarithmic returns."""
    prices = pd.DataFrame({
        "SPY": [100.0, 110.0, 121.0],
        "QQQ": [200.0, 220.0, 242.0],
    })

    _, log_returns, _ = calculate_metrics(prices)

    expected = np.log(1.10)

    assert log_returns["SPY"].iloc[0] == pytest.approx(expected)
    assert log_returns["QQQ"].iloc[1] == pytest.approx(expected)


def test_cumulative_returns():
    """Verify compounding over consecutive periods."""
    prices = pd.DataFrame({
        "SPY": [100.0, 125.0, 100.0],
        "QQQ": [200.0, 220.0, 242.0],
    })

    _, _, metrics = calculate_metrics(prices)

    assert metrics.loc["SPY", "Cumulative Return"] == pytest.approx(0.0)
    assert metrics.loc["QQQ", "Cumulative Return"] == pytest.approx(0.21)


def test_annualized_volatility():
    """Verify sample volatility and annualization."""
    prices = pd.DataFrame({
        "SPY": [100.0, 110.0, 99.0],
        "QQQ": [200.0, 210.0, 220.0],
    })

    _, _, metrics = calculate_metrics(prices)

    daily_returns = np.array([0.10, -0.10])
    expected = np.std(daily_returns, ddof=1) * np.sqrt(252)

    assert metrics.loc["SPY", "Annualized Volatility"] == pytest.approx(
        expected
    )
