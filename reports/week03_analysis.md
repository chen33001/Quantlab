# Week 3 — Return Distributions and Time-Series Statistics

## 1. Objective

Week 3 builds on the Week 2 SPY and QQQ feature dataset by examining the statistical properties and relationships of their daily returns. The analysis summarizes return distributions, measures cross-asset correlation and serial dependence, tests log prices and log returns for unit roots, and performs illustrative tests of whether average daily returns differ from zero.

The results are descriptive and diagnostic. They do not establish a profitable strategy or predict future returns.

## 2. Data and Methodology

### 2.1 Data

The analysis reads adjusted closing prices from `reports/week02_features.csv`; it does not download new market data. The aligned dataset contains 1,508 trading-day prices for SPY and QQQ, from January 2, 2020, through December 31, 2025. Daily simple returns are calculated for the 1,507 intervals from January 3, 2020, through December 31, 2025.

The script checks for the expected price columns and duplicate dates, sorts observations chronologically, and drops rows with missing prices before calculating returns.

### 2.2 Daily Returns and Descriptive Statistics

Daily simple returns are calculated as:

$$
r_t = \frac{P_t}{P_{t-1}} - 1
$$

where $P_t$ is the adjusted closing price on day $t$. For each return series, the analysis reports the mean, sample standard deviation, skewness, Fisher excess kurtosis, minimum, maximum, and 5th and 95th percentiles.

### 2.3 Correlation and Autocorrelation

Pearson correlation measures the linear relationship between SPY and QQQ daily returns. Lag-$k$ autocorrelation measures the correlation between a return and the return $k$ trading days earlier. The analysis calculates autocorrelation for lags 1 through 10 and a rolling 60-trading-day correlation between the two ETFs.

### 2.4 Augmented Dickey-Fuller Tests

The Augmented Dickey-Fuller (ADF) test is applied to the natural logarithm of each adjusted price series and each simple-return series. The null hypothesis is that the tested series has a unit root. The implementation includes a constant (`regression="c"`) and selects the lag length using AIC. At the 5% significance level, a p-value below 0.05 leads to rejection of the unit-root null.

Rejecting or failing to reject this null is not, by itself, proof that a series satisfies every condition of a stationary time-series model.

### 2.5 Illustrative Mean-Return Tests

Two-sided one-sample t-tests compare each sample's mean daily return with zero. The script also reports the Bonferroni threshold for 20 hypothetical tests:

$$
\alpha_{\mathrm{adjusted}} = \frac{0.05}{20} = 0.0025
$$

This threshold is illustrative; the script does not apply it to the two displayed tests.

## 3. Results

### 3.1 Descriptive Return Statistics

| Ticker | Mean / day | Std. dev. / day | Skewness | Excess kurtosis | Min | Max | 5th percentile | 95th percentile |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SPY | 0.0636% | 1.3070% | -0.2642 | 13.0465 | -10.9424% | 10.5019% | -1.8107% | 1.7710% |
| QQQ | 0.0844% | 1.5945% | -0.1439 | 7.0178 | -11.9788% | 12.0030% | -2.5330% | 2.3258% |

Both sample distributions have slightly negative skewness and strongly positive excess kurtosis. The negative skewness indicates some asymmetry toward the downside; the high excess kurtosis indicates substantially more pronounced tails than a normal distribution with comparable scale. These are sample characteristics, not forecasts.

QQQ has the larger daily standard deviation and wider 5th-to-95th percentile range in this sample. The observed minima and maxima are rare sample extremes and should not be treated as expected daily bounds.

### 3.2 Relationship Between SPY and QQQ

The full-period Pearson correlation of daily returns is **0.9365**, indicating a strong positive linear relationship over this sample. Both ETFs generally moved in the same direction on a given day, although their returns were not identical.

The 60-day rolling correlation ranged from **0.7323** to **0.9929** and ended at **0.9610** on December 31, 2025. The rolling measure varied over time, so the full-period correlation should not be interpreted as constant.

### 3.3 Return Autocorrelation

Selected autocorrelation estimates are shown below; the plotted output contains all ten lags.

| Lag | SPY | QQQ |
|---:|---:|---:|
| 1 | -0.1560 | -0.1404 |
| 5 | 0.0577 | 0.0391 |
| 9 | 0.1546 | 0.1428 |
| 10 | -0.0479 | -0.0568 |

The estimates change sign and are generally modest in magnitude. The analysis does not calculate confidence intervals or test these individual autocorrelations for statistical significance, so they should not be interpreted as confirmed exploitable patterns.

### 3.4 ADF Unit-Root Tests

| Series | ADF statistic | p-value | 5% critical value | Decision at 5% |
|---|---:|---:|---:|---|
| SPY log price | -0.5865 | 0.8740 | -2.8635 | Fail to reject unit root |
| QQQ log price | -0.9286 | 0.7784 | -2.8635 | Fail to reject unit root |
| SPY log return | -12.0886 | 2.15 × 10⁻²² | -2.8635 | Reject unit root |
| QQQ log return | -12.3262 | 6.58 × 10⁻²³ | -2.8635 | Reject unit root |

At the 5% level, the tests fail to reject the unit-root null for both log price series, but reject it for both log-return series. This is consistent with the common empirical distinction between trending price levels and more stable return series, subject to the ADF test's assumptions and limitations.

### 3.5 Tests of Mean Daily Return

| Ticker | t-statistic | Two-sided p-value | Result at 5% |
|---|---:|---:|---|
| SPY | 1.888 | 0.0592 | Fail to reject zero mean |
| QQQ | 2.056 | 0.0400 | Reject zero mean |

At the nominal 5% level, the QQQ sample mean differs from zero while the SPY sample mean does not. If the illustrative 20-test Bonferroni threshold of 0.0025 were applied, neither p-value would pass that more stringent threshold. Statistical significance in this historical sample does not imply a reliable or economically meaningful future return.

### 3.6 Visual Summary

![Week 3 daily return distributions, return scatter, autocorrelation, and rolling correlation](week03_statistics.png)

**Figure 1.** Daily return distributions (top left), SPY-versus-QQQ daily return scatter (top right), autocorrelation through lag 10 (bottom left), and 60-day rolling return correlation (bottom right).

The histogram shows concentrated daily returns with occasional large observations. The scatter plot visualizes the strong positive relationship, while the lower panels show that return autocorrelation varies by lag and cross-asset correlation changes over time.

## 4. Outputs and Implementation

Reusable validation and statistical functions are implemented in `src/quantlab/statistics.py`; the analysis workflow is in `src/quantlab/week3_analysis.py`. Running the workflow produces:

- `week03_summary.csv` — descriptive return statistics.
- `week03_correlation.csv` — Pearson correlation matrix.
- `week03_autocorr.csv` — autocorrelation estimates for lags 1 through 10.
- `week03_adf_results.csv` — ADF statistics, p-values, critical values, and decisions.
- `week03_statistics.png` — the four-panel visualization above.

The repository test suite also exercises the Week 3 statistical helpers.

## 5. Limitations

1. **Historical sample.** The results cover one date range and may change with a different period or revised source data.
2. **Distribution and dependence.** Daily financial returns may be heavy-tailed, heteroskedastic, and serially dependent; standard t-test assumptions may therefore be imperfect.
3. **Correlation is not causation.** High return correlation does not explain why the assets move together and does not guarantee a stable relationship.
4. **ADF scope.** ADF tests examine a unit-root null under specified deterministic and lag assumptions; they do not prove all forms of stationarity or identify structural breaks.
5. **Multiple testing.** The printed Bonferroni threshold assumes 20 planned tests; it is not automatically applied to the two illustrative t-tests.
6. **No strategy evaluation.** The analysis does not include transaction costs, execution assumptions, portfolio construction, or out-of-sample strategy testing.

## 6. Conclusion

Week 3 adds reusable statistical analysis to the QuantLab workflow. Over the 2020–2025 sample, SPY and QQQ daily returns were strongly positively correlated, showed modest negative skewness and high positive excess kurtosis, and had no unit-root evidence under the ADF tests applied to returns. The corresponding log-price tests did not reject a unit root.

These statistics help characterize historical return behavior and data properties, but they do not establish a trading edge. Any subsequent strategy research should account for heavy tails, changing correlations, statistical uncertainty, and realistic trading costs.

## 7. Next Steps

Use the validated return data to formulate a clearly specified strategy hypothesis, then evaluate it with a benchmark, realistic transaction costs, and out-of-sample or walk-forward testing. Risk and significance measures should be selected before examining strategy results to limit data-mining bias.

---

**Project:** QuantLab
**Module:** Week 3 — Return Distributions and Time-Series Statistics
**Implementation:** Python, pandas, NumPy, SciPy, statsmodels, and Matplotlib
**Data Source:** Week 2 adjusted-price features derived from Yahoo Finance via `yfinance`
**Purpose:** Educational and research use only; not financial advice.