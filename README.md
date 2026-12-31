# Option Lab

How much would a retailer pay to limit the cost of a supplier invoice without giving up the benefit of a weaker euro? Option Lab explores that trade-off through a purchasing case. A separate equity model compares Black–Scholes and Monte Carlo valuations.

[Open Option Lab in your browser](https://ailunlin.github.io/option-lab/) · [View the pricing functions](dashboard.py#L15-L37) · [Ellen Lin’s portfolio](https://ailunlin.github.io/#projects)

[![A €100,000 purchase order from Milan with three ways to pay within 90 days](./milan-order.jpg)](https://ailunlin.github.io/option-lab/#explore)

## The Milan order

A fictional Taipei boutique owes €100,000 in 90 days and has a budget of NT$3.6 million. The buyer can wait, lock in a forward rate of NT$35.40 per euro, or buy a euro call with a strike of NT$35.00 and a premium of NT$0.60 per euro.

| Payment method | At NT$33 per euro | At NT$38 per euro |
| --- | ---: | ---: |
| Buy at spot | NT$3,300,000 | NT$3,800,000 |
| Forward | NT$3,540,000 | NT$3,540,000 |
| Call including premium | NT$3,360,000 | NT$3,560,000 |

Both hedges keep the order within budget. The call costs less than the forward when the euro falls below NT$34.80. Its maximum cost is NT$20,000 higher than the fixed forward payment. These are hypothetical quotes, excluding fees and financing.

## A lower upfront cost or more upside?

In this separate equity example, a call with a $100 strike costs $10.45 per share. Selling a second call at a $110 strike reduces the upfront cost to $4.41, but caps the spread’s profit at $5.59. At a final share price of $132.99, the original call earns $22.54.

[![Strategy Studio compares a bull call spread in black with a single long call in bronze, showing profit at expiry and break-even prices](./strategy-studio.jpg)](https://ailunlin.github.io/option-lab/#strategy)

[Compare the two strategies](https://ailunlin.github.io/option-lab/#strategy) by pinning **Long Call**, selecting **Bull Call Spread** and moving the stock price slider.

## Explore the analysis

- [Business cases and questions](https://ailunlin.github.io/option-lab/#explore) cover retail purchasing, earnings, portfolio protection and fuel costs in English and Traditional Chinese.
- [Strategy Studio](https://ailunlin.github.io/option-lab/#strategy) compares six starting strategies and custom positions by break-even price and potential gains and losses.
- [Market Replay](https://ailunlin.github.io/option-lab/#replay) separates historical policy rates from illustrative equity paths. [Greeks](https://ailunlin.github.io/option-lab/#greeks) isolates one change at a time.
- [Pricing Lab](https://ailunlin.github.io/option-lab/#pricing) shows convergence up to one million draws. Export the results as a CSV or generate a [PDF research note](https://ailunlin.github.io/option-lab/#research).

The [browser source](https://github.com/ailunlin/ailunlin.github.io/tree/main/option-lab) lives in the portfolio repository. This repository contains the original Python implementation.

The [original Python dashboard](https://option-lab-j4cheu6wq7houb3oubmmfx.streamlit.app/) includes a performance test and optional private AI commentary. Streamlit may take time to wake up. Both editions use the same seed and pricing assumptions.

## My contribution

I defined the requirements and tested the pricing model across four market scenarios. I compared call and put estimates with the analytical benchmark and checked how the gap changed as the sample grew. Development was AI-assisted.

## Worked example

The strike is $100, maturity is one year and the annual risk-free rate is 5%. Each row uses 100,000 simulated terminal prices, seed 42 and no dividends. Prices in USD are rounded to four decimal places.

| Scenario | Spot | Volatility | Call · Black–Scholes | Call · Monte Carlo | Put · Black–Scholes | Put · Monte Carlo |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Normal | 100 | 20% | 10.4506 | 10.4205 | 5.5735 | 5.6122 |
| Bull | 120 | 20% | 26.1690 | 26.1093 | 1.2920 | 1.3147 |
| Bear | 80 | 20% | 1.8594 | 1.8755 | 16.9824 | 17.0534 |
| High volatility | 100 | 50% | 21.7926 | 21.8019 | 16.9155 | 17.0230 |

At the same $100 spot price, raising volatility from 20% to 50% more than doubles the analytical call price. The simulated put differs from its analytical benchmark by about $0.04 in the normal scenario and $0.11 in the high-volatility scenario. A fixed simulation budget can give different levels of precision across scenarios.

These values were recomputed from the pricing functions using NumPy 2.3.5 and the Python standard library normal CDF. The dashboard uses SciPy for the normal CDF. The analytical prices satisfied put–call parity in all four cases.

## How to check the results

1. Choose **Normal** in [Pricing Lab](https://ailunlin.github.io/option-lab/#pricing) or **Normal Market** in Streamlit and set the inputs to the values above. Compare call and put prices separately.
2. Select **High Volatility** and keep the other inputs fixed. Both analytical prices should increase.
3. For a fixed scenario, vary the simulation count from 1,000 to 1,000,000. Sampling error can rise between individual steps. The seed is fixed to make comparisons reproducible.
4. For each scenario, check that the analytical call minus the put equals the spot minus the discounted strike.

## Run locally

With Python installed, run these commands in the repository directory.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run dashboard.py
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`. The dependencies are listed in [requirements.txt](requirements.txt). Pricing and charts work independently of the optional owner-only AI commentary. Keep any local credentials out of version control.

## Interpretation and limits

The simulation estimates discounted European payoffs under a risk-neutral model with constant volatility and interest rates. Both methods use the same assumptions. Agreement checks numerical consistency and does not establish a market price or predict future returns.
