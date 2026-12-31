
import numpy as np
import pandas as pd
import pytest

from src.quantlab.statistics import (
    daily_returns,
    descriptive_stats,
    correlation_matrix,
    lag_autocorrelation,
    bonferroni_threshold,
    one_sample_ttest,
)


def test_daily_returns():
    prices = pd.DataFrame({
        "SPY": [100, 110, 99]
    })

    result = daily_returns(prices)

    assert result["SPY"].iloc[0] == pytest.approx(0.10)
    assert result["SPY"].iloc[1] == pytest.approx(-0.10)


def test_invalid_prices():
    prices = pd.DataFrame({
        "SPY": [100, 0, 105]
    })

    with pytest.raises(ValueError):
        daily_returns(prices)


def test_descriptive_stats():
    returns = pd.DataFrame({
        "SPY": [0.01, 0.02, 0.03]
    })

    result = descriptive_stats(returns)

    assert result.loc["SPY", "mean"] == pytest.approx(0.02)
    assert result.loc["SPY", "std"] == pytest.approx(0.01)


def test_perfect_positive_correlation():
    returns = pd.DataFrame({
        "SPY": [1.0, 2.0, 3.0, 4.0],
        "QQQ": [2.0, 4.0, 6.0, 8.0],
    })

    result = correlation_matrix(returns)

    assert result.loc["SPY", "QQQ"] == pytest.approx(1.0)


def test_perfect_negative_correlation():
    returns = pd.DataFrame({
        "SPY": [1.0, 2.0, 3.0, 4.0],
        "QQQ": [8.0, 6.0, 4.0, 2.0],
    })

    result = correlation_matrix(returns)

    assert result.loc["SPY", "QQQ"] == pytest.approx(-1.0)


def test_autocorrelation():
    series = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0])

    result = lag_autocorrelation(series, max_lag=2)

    assert result.loc[1] == pytest.approx(1.0)
    assert result.loc[2] == pytest.approx(1.0)


def test_bonferroni():
    assert bonferroni_threshold(
        0.05, 20
    ) == pytest.approx(0.0025)


def test_invalid_bonferroni():
    with pytest.raises(ValueError):
        bonferroni_threshold(0.05, 0)


def test_mean_ttest():
    series = pd.Series([-1.0, 0.0, 1.0])

    statistic, p_value = one_sample_ttest(series)

    assert statistic == pytest.approx(0.0)
    assert p_value == pytest.approx(1.0)
