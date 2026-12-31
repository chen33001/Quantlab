
import numpy as np
import pandas as pd


def validate_prices(prices: pd.DataFrame) -> pd.DataFrame:
    """Validate a daily adjusted-price table."""
    if prices.empty:
        raise ValueError("Price data is empty.")

    if not isinstance(prices.index, pd.DatetimeIndex):
        raise ValueError("Index must be a DatetimeIndex.")

    if prices.index.has_duplicates:
        raise ValueError("Duplicate timestamps found.")

    if not prices.index.is_monotonic_increasing:
        raise ValueError("Dates must be sorted ascending.")

    if prices.columns.has_duplicates:
        raise ValueError("Duplicate ticker columns found.")

    clean = prices.copy().astype(float)

    values = clean.to_numpy()
    if np.isinf(values).any():
        raise ValueError("Infinite price values found.")

    if (values[~np.isnan(values)] <= 0).any():
        raise ValueError("Prices must be positive.")

    if clean.isna().all().any():
        raise ValueError("At least one ticker has no data.")

    # Align to common valid observations for this study.
    return clean.dropna()


def sma(prices: pd.Series, window: int = 20) -> pd.Series:
    """Simple moving average with full-window warm-up."""
    if window < 1:
        raise ValueError("window must be positive.")
    return prices.rolling(window, min_periods=window).mean()


def ema(prices: pd.Series, span: int = 20) -> pd.Series:
    """Exponential moving average, seeded at first price."""
    if span < 1:
        raise ValueError("span must be positive.")
    return prices.ewm(
        span=span, adjust=False, min_periods=span
    ).mean()


def rolling_volatility(
    prices: pd.Series,
    window: int = 20,
    periods_per_year: int = 252,
) -> pd.Series:
    """Rolling annualized sample volatility of simple returns."""
    if window < 2 or periods_per_year < 1:
        raise ValueError("Invalid rolling volatility parameters.")

    returns = prices.pct_change(fill_method=None)

    return (
        returns.rolling(window, min_periods=window).std(ddof=1)
        * np.sqrt(periods_per_year)
    )


def rsi_wilder(prices: pd.Series, period: int = 14) -> pd.Series:
    """Wilder RSI using an SMA seed and recursive smoothing."""
    if period < 2:
        raise ValueError("period must be >= 2.")

    prices = prices.astype(float)
    result = pd.Series(np.nan, index=prices.index, dtype=float)

    if len(prices) <= period:
        return result

    delta = prices.diff()
    gains = delta.clip(lower=0).to_numpy()
    losses = (-delta.clip(upper=0)).to_numpy()

    avg_gain = gains[1:period + 1].mean()
    avg_loss = losses[1:period + 1].mean()

    def to_rsi(gain, loss):
        if gain == 0 and loss == 0:
            return 50.0
        if loss == 0:
            return 100.0
        if gain == 0:
            return 0.0
        rs = gain / loss
        return 100.0 - 100.0 / (1.0 + rs)

    result.iloc[period] = to_rsi(avg_gain, avg_loss)

    for i in range(period + 1, len(prices)):
        avg_gain = (
            (period - 1) * avg_gain + gains[i]
        ) / period
        avg_loss = (
            (period - 1) * avg_loss + losses[i]
        ) / period

        result.iloc[i] = to_rsi(avg_gain, avg_loss)

    return result
