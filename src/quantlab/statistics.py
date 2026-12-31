
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.tsa.stattools import adfuller


def daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Compute aligned simple daily returns."""
    if prices.empty:
        raise ValueError("Empty price data.")

    if prices.isna().any().any():
        raise ValueError("Missing prices must be handled first.")

    if not np.isfinite(prices.to_numpy()).all():
        raise ValueError("Prices must be finite.")

    if (prices <= 0).any().any():
        raise ValueError("Prices must be positive.")

    return prices.pct_change(fill_method=None).iloc[1:]


def descriptive_stats(returns: pd.DataFrame) -> pd.DataFrame:
    """Descriptive statistics for each return series."""
    result = pd.DataFrame(index=returns.columns)

    result["mean"] = returns.mean()
    result["std"] = returns.std(ddof=1)
    result["skewness"] = returns.skew()
    result["excess_kurtosis"] = returns.kurt()
    result["min"] = returns.min()
    result["max"] = returns.max()
    result["q05"] = returns.quantile(0.05)
    result["q95"] = returns.quantile(0.95)

    return result


def correlation_matrix(
    returns: pd.DataFrame,
) -> pd.DataFrame:
    """Pearson correlation between asset returns."""
    return returns.corr(method="pearson")


def lag_autocorrelation(
    series: pd.Series,
    max_lag: int = 10,
) -> pd.Series:
    """Autocorrelation for lags 1 through max_lag."""
    if max_lag < 1:
        raise ValueError("max_lag must be positive.")

    return pd.Series(
        {
            lag: series.autocorr(lag=lag)
            for lag in range(1, max_lag + 1)
        },
        name="autocorrelation",
    )


def adf_test(
    series: pd.Series,
    regression: str = "c",
) -> dict:
    """Augmented Dickey-Fuller unit-root test."""
    values = series.dropna().astype(float)

    if len(values) < 30:
        raise ValueError("Need at least 30 observations.")

    if not np.isfinite(values.to_numpy()).all():
        raise ValueError("Non-finite observations found.")

    statistic, pvalue, used_lag, nobs, critical, _ = adfuller(
        values,
        regression=regression,
        autolag="AIC",
    )

    return {
        "adf_statistic": statistic,
        "p_value": pvalue,
        "used_lag": used_lag,
        "observations": nobs,
        "critical_5pct": critical["5%"],
        "reject_unit_root_5pct": pvalue < 0.05,
    }


def bonferroni_threshold(
    alpha: float,
    num_tests: int,
) -> float:
    """Family-wise significance threshold."""
    if not 0 < alpha < 1:
        raise ValueError("alpha must be in (0, 1).")

    if num_tests < 1:
        raise ValueError("num_tests must be >= 1.")

    return alpha / num_tests


def one_sample_ttest(
    series: pd.Series,
) -> tuple[float, float]:
    """Illustrative two-sided test against mean zero."""
    values = series.dropna().to_numpy(dtype=float)

    if len(values) < 2:
        raise ValueError("Insufficient observations.")

    test = stats.ttest_1samp(values, popmean=0.0)
    return float(test.statistic), float(test.pvalue)
