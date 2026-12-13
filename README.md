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
Stress testing observed 5 different sceenarios: base, PD x 1.5, correlation up to 0.25, LGD + 10 points, and all three combined. 