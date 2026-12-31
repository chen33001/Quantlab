
import numpy as np
import pandas as pd
import pytest

from src.quantlab.indicators import (
    validate_prices,
    sma,
    ema,
    rsi_wilder,
    rolling_volatility,
)


def test_validate_prices_removes_missing_rows():
    index = pd.date_range("2026-01-01", periods=3)
    prices = pd.DataFrame(
        {"SPY": [100.0, np.nan, 102.0]},
        index=index,
    )

    result = validate_prices(prices)

    assert len(result) == 2
    assert not result.isna().any().any()


def test_validate_prices_rejects_duplicate_dates():
    index = pd.to_datetime([
        "2026-01-01", "2026-01-01"
    ])
    prices = pd.DataFrame(
        {"SPY": [100.0, 101.0]},
        index=index,
    )

    with pytest.raises(ValueError):
        validate_prices(prices)


def test_sma():
    prices = pd.Series([10.0, 12.0, 14.0, 16.0])

    result = sma(prices, window=3)

    assert pd.isna(result.iloc[0])
    assert pd.isna(result.iloc[1])
    assert result.iloc[2] == pytest.approx(12.0)
    assert result.iloc[3] == pytest.approx(14.0)


def test_ema():
    prices = pd.Series([10.0, 12.0, 14.0])

    result = ema(prices, span=2)

    # alpha = 2 / (2 + 1)
    expected = 10.0 * (1/3) + 12.0 * (2/3)

    assert result.iloc[1] == pytest.approx(expected)


def test_rsi_uptrend():
    prices = pd.Series(
        np.arange(100.0, 120.0)
    )

    result = rsi_wilder(prices, period=14)

    assert result.iloc[14] == pytest.approx(100.0)
    assert result.iloc[-1] == pytest.approx(100.0)


def test_rsi_downtrend():
    prices = pd.Series(
        np.arange(120.0, 100.0, -1.0)
    )

    result = rsi_wilder(prices, period=14)

    assert result.iloc[-1] == pytest.approx(0.0)


def test_rsi_flat_prices():
    prices = pd.Series([100.0] * 20)

    result = rsi_wilder(prices, period=14)

    assert result.iloc[-1] == pytest.approx(50.0)


def test_rolling_volatility_constant_returns():
    prices = pd.Series([100.0] * 30)

    result = rolling_volatility(
        prices, window=20
    )

    assert result.iloc[-1] == pytest.approx(0.0)
