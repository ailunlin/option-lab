# Option Lab

How closely does a Monte Carlo simulation track the Black–Scholes price of a European option? This Python and Streamlit dashboard compares call and put prices, shows the absolute difference and plots convergence as the simulation count changes.

[Open Option Lab in your browser](https://ailunlin.github.io/option-lab/) · [View the pricing functions](dashboard.py#L15-L37) · [Ellen Lin’s portfolio](https://ailunlin.github.io/#projects)

The [interactive edition](https://ailunlin.github.io/option-lab/) calculates prices and draws charts on your device. Select a scenario or edit the assumptions, then explore price paths, convergence and payoffs. Export the comparison as a CSV. No sign-in or server wake-up is needed. [Browser source](https://github.com/ailunlin/ailunlin.github.io/tree/main/option-lab).

The [original Python dashboard](https://option-lab-j4cheu6wq7houb3oubmmfx.streamlit.app/) includes a performance test and optional private AI commentary. Streamlit may take time to wake up. Both editions use the same seed and pricing assumptions.

## My contribution

I defined the functional requirements and tested this AI-assisted project. My checks covered four preset market scenarios, price comparisons and convergence charts. The dashboard also accepts custom inputs.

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

1. Choose **Normal** in the browser edition or **Normal Market** in Streamlit and set the inputs to the values above. Compare call and put prices separately.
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
