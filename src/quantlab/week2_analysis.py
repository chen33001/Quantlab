
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf

try:
    from src.quantlab.indicators import (
        validate_prices, sma, ema,
        rsi_wilder, rolling_volatility,
    )
except ModuleNotFoundError:
    from quantlab.indicators import (
        validate_prices, sma, ema,
        rsi_wilder, rolling_volatility,
    )


START = "2020-01-01"
END = "2026-01-01"
TICKERS = ["SPY", "QQQ"]


def get_market_data() -> pd.DataFrame:
    raw = yf.download(
        TICKERS,
        start=START,
        end=END,
        auto_adjust=True,
        progress=False,
        threads=False,
    )

    if raw.empty:
        raise RuntimeError("Market data download failed.")

    prices = raw["Close"][TICKERS].copy()
    return validate_prices(prices)


def build_features(prices: pd.DataFrame) -> pd.DataFrame:
    result = pd.DataFrame(index=prices.index)

    for ticker in TICKERS:
        close = prices[ticker]

        result[f"{ticker}_close"] = close
        result[f"{ticker}_return"] = close.pct_change(
            fill_method=None
        )
        result[f"{ticker}_sma20"] = sma(close, 20)
        result[f"{ticker}_sma50"] = sma(close, 50)
        result[f"{ticker}_ema20"] = ema(close, 20)
        result[f"{ticker}_rsi14"] = rsi_wilder(close, 14)
        result[f"{ticker}_vol20"] = rolling_volatility(
            close, 20
        )

    return result


def make_chart(features: pd.DataFrame) -> None:
    fig, axes = plt.subplots(
        3, 1, figsize=(13, 10), sharex=True
    )

    close = features["SPY_close"]

    axes[0].plot(close, label="SPY Close")
    axes[0].plot(
        features["SPY_sma20"], label="SMA 20"
    )
    axes[0].plot(
        features["SPY_sma50"], label="SMA 50"
    )
    axes[0].plot(
        features["SPY_ema20"], label="EMA 20"
    )
    axes[0].set_ylabel("Adjusted Price (USD)")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    axes[1].plot(
        features["SPY_rsi14"], label="RSI 14"
    )
    axes[1].axhline(70, linestyle="--")
    axes[1].axhline(30, linestyle="--")
    axes[1].set_ylabel("RSI")
    axes[1].set_ylim(0, 100)
    axes[1].grid(alpha=0.3)

    axes[2].plot(
        features["SPY_vol20"] * 100,
        label="20-day Annualized Volatility"
    )
    axes[2].set_ylabel("Volatility (%)")
    axes[2].set_xlabel("Date")
    axes[2].legend()
    axes[2].grid(alpha=0.3)

    fig.suptitle("QuantLab Week 2 - SPY Indicators")
    fig.tight_layout()

    Path("reports").mkdir(exist_ok=True)
    fig.savefig(
        "reports/week02_indicators.png",
        dpi=150,
        bbox_inches="tight",
    )
    plt.close(fig)


def main():
    prices = get_market_data()
    features = build_features(prices)

    Path("reports").mkdir(exist_ok=True)
    features.to_csv("reports/week02_features.csv")

    make_chart(features)

    print("\nLatest available observations:")
    print(features.tail().round(4))
    print("\nMissing feature values:")
    print(features.isna().sum())
    print("\nWeek 2 analysis completed.")


if __name__ == "__main__":
    main()
