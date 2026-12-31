
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.quantlab.statistics import (
    daily_returns,
    descriptive_stats,
    correlation_matrix,
    lag_autocorrelation,
    adf_test,
    bonferroni_threshold,
    one_sample_ttest,
)


REPORTS = Path("reports")


def main():
    source = REPORTS / "week02_features.csv"

    data = pd.read_csv(
        source, index_col=0, parse_dates=True
    )

    columns = ["SPY_close", "QQQ_close"]

    if not all(col in data.columns for col in columns):
        raise ValueError(
            f"Expected columns: {columns}"
        )

    prices = data[columns].copy()
    prices.columns = ["SPY", "QQQ"]

    if prices.index.has_duplicates:
        raise ValueError("Duplicate dates detected.")

    prices = prices.sort_index().dropna()

    returns = daily_returns(prices)
    log_returns = np.log(prices / prices.shift(1)).dropna()

    # Descriptive statistics
    summary = descriptive_stats(returns)
    summary.to_csv(REPORTS / "week03_summary.csv")

    # Correlation and autocorrelation
    corr = correlation_matrix(returns)
    corr.to_csv(REPORTS / "week03_correlation.csv")

    autocorr = pd.DataFrame({
        ticker: lag_autocorrelation(
            returns[ticker], max_lag=10
        )
        for ticker in returns.columns
    })
    autocorr.to_csv(REPORTS / "week03_autocorr.csv")

    # ADF tests on log prices and log returns
    adf_results = {}

    for ticker in prices.columns:
        adf_results[f"{ticker}_log_price"] = adf_test(
            np.log(prices[ticker])
        )
        adf_results[f"{ticker}_log_return"] = adf_test(
            log_returns[ticker]
        )

    adf_table = pd.DataFrame.from_dict(
        adf_results, orient="index"
    )
    adf_table.to_csv(
        REPORTS / "week03_adf_results.csv"
    )

    # Illustrative t-tests
    for ticker in returns.columns:
        t_stat, p_value = one_sample_ttest(
            returns[ticker]
        )
        print(
            f"{ticker} mean-return t-test: "
            f"t={t_stat:.3f}, p={p_value:.4f}"
        )

    print(
        "Bonferroni threshold for 20 tests:",
        bonferroni_threshold(0.05, 20),
    )

    # Visualization
    fig, axes = plt.subplots(
        2, 2, figsize=(12, 9)
    )

    for ticker in returns.columns:
        axes[0, 0].hist(
            returns[ticker] * 100,
            bins=60,
            alpha=0.5,
            label=ticker,
            density=True,
        )

    axes[0, 0].set_title("Daily Return Distribution")
    axes[0, 0].set_xlabel("Daily Return (%)")
    axes[0, 0].legend()

    axes[0, 1].scatter(
        returns["SPY"] * 100,
        returns["QQQ"] * 100,
        alpha=0.25,
        s=9,
    )
    axes[0, 1].set_title("SPY vs QQQ Daily Returns")
    axes[0, 1].set_xlabel("SPY Return (%)")
    axes[0, 1].set_ylabel("QQQ Return (%)")

    autocorr.plot.bar(ax=axes[1, 0])
    axes[1, 0].set_title("Return Autocorrelation")
    axes[1, 0].set_xlabel("Lag")
    axes[1, 0].axhline(0, color="black", linewidth=0.6)

    rolling_corr = (
        returns["SPY"]
        .rolling(60)
        .corr(returns["QQQ"])
    )
    rolling_corr.plot(ax=axes[1, 1])
    axes[1, 1].set_title(
        "60-Day Rolling Return Correlation"
    )
    axes[1, 1].set_ylim(-1, 1)

    fig.tight_layout()
    fig.savefig(
        REPORTS / "week03_statistics.png",
        dpi=150,
    )
    plt.close(fig)

    print("\nSummary:")
    print(summary.round(5))
    print("\nCorrelation:")
    print(corr.round(4))
    print("\nADF:")
    print(adf_table.round(4))
    print("\nWeek 3 completed.")


if __name__ == "__main__":
    main()
