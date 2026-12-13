# Credit Portfolio Loss Simulator

## What is it
This is a Monte Carlo credit portfolio simulator using a one-factor Vasicek model. It simulates losses on a 100-loan portfolio, comparing independent vs correlated defaults, and stress-testing across 5 separate scenarios measuring expected loss, 99.9% VaR and expected shortfall. 

## Key Result
The Vasicek model showed that correlated defaults produced 2.3x higher losses in the tail, despite average losses (EL) being the same. This can be seen below: 

| | Independent | Correlated (ρ = 0.15) |
|---|---|---|
| Expected loss | $1.06m | $1.06m |
| 99.9% VaR | $4.09m | $9.27m |
| Expected shortfall | $4.47m | $10.69m |

In broader economic downturns, systemic risk, correlations between assets rise causing defaults to cluster, so a model with independent defaults would grossly underestimate losses observed in the tails. 

## Stress Testing
Stress testing covered 5 different scenarios on the correlated model: base, PD x 1.5, correlation up to 0.25, LGD + 10 points, and all three combined. 

![99.9% VaR by stress scenario](stress_bars.png)

Based on the bar chart, the correlation shock had the greatest impact of the individual scenarios, lifting VaR by about 46% (more than a 50% increase in every PD), while leaving EL unchanged. The combined scenario more than doubles the base scenario. 

![Loss distribution: base vs combined stress](stress_hist.png)

This is a graphical representation of the whole distribution shifting along the x-axis. This shows greater density in the middle along with much longer tails. The combined-scenario VaR is 2.3x the base.  

## Validation

In our validation, we ran a check with our simulator against a closed-form Vasicek formula, for a uniform portfolio (PD 2%, correlation = 0.15). The simulated 99.9% loss rate was 17.85% (2,000 loans, 50,000 scenarios) compared with 17.63% from the formula. A small difference was expected as the formula assumes an infinitely large portfolio while the simulation used 2,000 loans and a finite number of scenarios. 

## Which loans drive the tail

The loans were ranked in two different ways: by expected loss and contribution to tail losses. Only two loans, 0 and 31, appeared in both top 5 lists. So most of the loans that actually contributed to the biggest losses in the tail were not expected to have significant losses in the first place. For example, loan 23 was not in the top 5 of loans with the greatest expected loss and had a 2.4% PD, but the largest loss-if-default in the portfolio (about $1.05m), making it the second-largest contributor to tail losses. This shows that concentrating on limiting expected loss won't stop significant losses from happening and large losses can come from lower probability assets or loans. This is part of the reason why exposure size and concentration limits should be taken into consideration when seeking to minimise losses within the portfolio. 

## Limitations

- **The tail estimates are noisy**. At a 99.9% level, there are only about 50 scenarios out of a total of 50,000. This represents low density in the tails so VaR and ES estimates may be imprecise. Running more simulations would add to this population and reduce noise. 
- **The portfolio used is synthetic** and does not represent real data. 
- **LGD is fixed** and doesn't represent LGD in practice where it can rise during economic downturns, mirroring defaults.
- **This is a single-factor model**, where every loan has the same correlation with a single common factor. A multi-factor version that contains portions of assets with higher correlations would be more realistic. 

## How to run 
Requires Python 3 with NumPy, SciPy, pandas and Matplotlib.

```python
import credit_sim
losses = credit_sim.simulate_vasicek(pdef, lgd, ead, rho=0.15, n_sims=50_000, seed=0)
credit_sim.risk_metrics(losses)
```

The full analysis is in `credit_sim_workbook.ipynb`.