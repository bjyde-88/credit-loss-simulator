import numpy as np
from scipy.stats import norm

def simulate_independent(pdef, lgd, ead, n_sims, seed):
    """
    Simulate portfolio losses with independent defaults.
    
    Takes arrays of PD, LGD and EAD (one per loan), the number of scenarios
    and a seed. Returns an array of losses, one per scenario.
    """
    rng = np.random.default_rng(seed)
    u = rng.uniform(size=(n_sims, len(pdef)))
    losses = (ead * lgd * (u < pdef)).sum(axis=1)
    return losses

def simulate_vasicek(pdef, lgd, ead, rho, n_sims, seed):
    """
    Simulate portfolio losses with correlated defaults (one-factor Vasicek model)

    Takes arrays of PD, LGD and EAD (one per loan), the asset correlation rho, and 
    the number of scenarios and a seed. Returns an array of losses, one per scenario.
    """
    # three checks
    if not 0 <= rho < 1:
        raise ValueError(f'rho must be in [0, 1), got {rho}')
    if np.any((pdef <= 0)| (pdef >= 1)):
        raise ValueError(f'every PD must be strictly between 0 and 1')
    if not len(pdef) == len(lgd) == len(ead):
        raise ValueError('three arrays must have same length')
    
    rng = np.random.default_rng(seed)
    Y = rng.standard_normal((n_sims, 1))
    eps = rng.standard_normal((n_sims, len(pdef)))
    X = np.sqrt(rho) * Y + np.sqrt(1 - rho) * eps
    losses = (ead * lgd * (X < norm.ppf(pdef))).sum(axis=1)
    return losses     


def risk_metrics(losses, alpha=0.999):
    """
    Summarises an array of simulated losses into four risk measures:
    expected loss (el), value at risk (var), expected shortfall (es) and unexpected loss (ul).

    Takes the losses and a confidence level, alpha (default 0.999).

    Returns a dict with the four values.
    """
    el = losses.mean()
    var = np.quantile(losses, alpha)
    es = losses[losses>=var].mean()
    ul = var - el
    return {'el': el, 'var': var, 'es': es, 'ul':ul}