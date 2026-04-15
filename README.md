# OptiQuant Option pricing toolkit

A Python project for estimating European call and put option prices using several approaches: **machine learning (e.g. XGBoost, Random Forest)**, **Monte Carlo simulation**, **Black–Scholes**, and **binomial trees**, with **backtesting** support.

## Features

- Fetches **real-time stock data** via `yfinance`.
- Prices **calls and puts** with:
  - Machine learning models
  - Monte Carlo
  - Black–Scholes
  - Binomial tree
- **Backtesting** on historical data
- **Historical volatility** from daily returns
- **Greeks**: Delta, Gamma, Vega, Theta, Rho
- **Implied volatility** from market prices
- **Plots** comparing methods and option price vs. underlying

## Inputs

1. Stock ticker
2. Stock price (S)
3. Strike (K)
4. Days to expiration
5. Risk-free rate (r)
6. Market price of the option

## Outputs

- `**output/options_report.txt`** — prices, Greeks, implied vol  
- **Figures** — method comparison, option vs. stock price, Monte Carlo paths, convergence, payoff histogram

### Sample report excerpt

```
  Options Pricing and Greeks Calculation Report

  1. User Inputs:
  - Option type: call
  - Stock Ticker: AAPL
  ...
```

## Project layout

```
.
├── README.md
├── option_pricing_app.py   # Streamlit UI (OptiQuant)
├── setup.py
├── requirements.txt
├── src/                    # Core modules
└── output/                 # Reports and plots
```

## Customisation

- Change the **ticker** (e.g. `AAPL` → `MSFT`).
- Adjust **strike**, **risk-free rate**, **time to maturity**, **volatility**.
- Tune **Monte Carlo** simulation count and **binomial** tree steps.

## How to run

1. Install dependencies:

```bash
pip install -r requirements.txt
```

or:

```bash
python setup.py install
```

1. Run the CLI / notebook pipeline from `src/` (`main.py` or `main.ipynb`), or launch the app:

```bash
streamlit run option_pricing_app.py
```

### Parameters (scripts)

- `ticker` — symbol (e.g. `AAPL`)  
- `K` — strike  
- `T` — time to maturity (years)  
- `r` — risk-free rate (annualised)  
- `mc_num_sim` — Monte Carlo paths  
- `bt_num_step` — binomial steps

## Method overview

### Monte Carlo

Paths under geometric Brownian motion; payoffs discounted at `r`.

### Black–Scholes

Closed-form call/put prices under lognormal dynamics.

### Binomial tree

Risk-neutral backward induction on a recombining tree.

### Greeks

Standard sensitivities (Δ, Γ, ν, Θ, ρ). Implied vol via numerical root-finding (e.g. Newton–Raphson, bisection, Brent).

## References

- [Black–Scholes — Investopedia](https://www.investopedia.com/terms/b/blackscholes.asp)  
- [Monte Carlo — Investopedia](https://www.investopedia.com/terms/m/montecarlosimulation.asp)  
- [Binomial model — Investopedia](https://www.investopedia.com/terms/b/binomialoptionpricing.asp)  
- [yfinance](https://pypi.org/project/yfinance/)  
- [Option data (example source)](https://optiondata.org/)

## Disclaimer

This software is for **education and research** only. It is not financial advice and is not suitable for live trading without independent validation and compliance review.