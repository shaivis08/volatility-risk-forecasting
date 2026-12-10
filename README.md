# Volatility and Risk Forecasting for the Nifty 50

Probabilistic forecasting of next-day Value at Risk (VaR) for the Nifty 50 index. The project compares classical volatility models with a neural quantile model, adds conformal calibration to target coverage, and evaluates everything with standard backtests.

**Status:** in progress (see the checklist below). All results are TBD until the experiments are run.

## Problem
Daily returns are close to unpredictable, but volatility clusters: calm and turbulent periods tend to persist. This project asks:

> Can a neural quantile model produce better-calibrated 1% and 5% next-day VaR forecasts than GARCH and simple baselines, and does conformal calibration improve its coverage?

## Approach
1. **Data:** daily Nifty 50 prices (`^NSEI`) from Yahoo Finance via `yfinance`, saved locally as CSV. Log returns are used throughout.
2. **Baselines**
   - Historical simulation (rolling 250-day empirical quantile)
   - Rolling-volatility normal VaR
   - GARCH(1,1) with Student-t errors (`arch` library), one-step-ahead rolling forecasts
3. **Neural model:** a quantile regression model in PyTorch (pinball loss) using lagged returns and rolling volatility features.
4. **Conformal calibration:** conformalized quantile regression on a held-out calibration period to adjust the predicted quantiles toward target coverage.
5. **Evaluation:** VaR exception rate, Kupiec proportion-of-failures test, Christoffersen independence test, and pinball loss, all on the out-of-sample test period.
6. **Dashboard (planned):** a small web app showing forecasts, intervals and exceptions.

## Data split (chronological, fixed before any modelling)
| Period | Use |
|---|---|
| up to 2017 | training |
| 2018-2019 | calibration (conformal) |
| 2020 onwards | test (includes the COVID crash) |

There is no shuffling. Rolling windows use only past data, and the test period is not used for tuning.

## Results
| Model | 1% VaR exception rate | 5% VaR exception rate | Kupiec p-value | Pinball loss |
|---|---|---|---|---|
| Historical simulation | TBD | TBD | TBD | TBD |
| Rolling-vol normal | TBD | TBD | TBD | TBD |
| GARCH(1,1)-t | TBD | TBD | TBD | TBD |
| Neural quantile model | TBD | TBD | TBD | TBD |
| Neural + conformal | TBD | TBD | TBD | TBD |

## Roadmap
- [ ] Data download, cleaning and exploratory analysis (returns, fat tails, volatility clustering)
- [ ] Baseline models and VaR backtests
- [ ] Neural quantile model
- [ ] Conformal calibration
- [ ] Final comparison and write-up
- [ ] Web dashboard

## Project structure
```
data/        raw and processed price data
notebooks/   exploration and experiments
src/         reusable code (data loading, models, evaluation)
```

## Setup
```bash
git clone <repo-url>
cd volatility-risk-forecasting
python -m venv .venv
source .venv/bin/activate
pip install yfinance pandas numpy matplotlib scipy statsmodels arch scikit-learn torch jupyter
```

## Limitations
- Yahoo Finance is an unofficial data source, so data quality is checked but not guaranteed.
- Conformal prediction's coverage guarantee assumes exchangeable data, which financial time series are not, so coverage here is approximate and is checked empirically.
- The Nifty 50 is an index, not a tradable asset, and no transaction costs or trading strategy are modelled.
- This is a research project, not financial advice.

## References
- Bollerslev (1986), Generalized Autoregressive Conditional Heteroskedasticity
- Kupiec (1995), Techniques for Verifying the Accuracy of Risk Measurement Models
- Christoffersen (1998), Evaluating Interval Forecasts
- Romano, Patterson, Candes (2019), Conformalized Quantile Regression
- Angelopoulos and Bates (2021), A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification
- Gibbs and Candes (2021), Adaptive Conformal Inference Under Distribution Shift