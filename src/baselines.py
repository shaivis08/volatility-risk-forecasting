import numpy as np
from scipy.stats import norm
def historical_simulation(returns, alpha, window = 250):

    var = returns.rolling(window).quantile(alpha).shift(1)

    return var

def rolling_normal_var(returns, alpha, window = 250):
    
    std = returns.rolling(window).std().shift(1)
    z_alpha = norm.ppf(alpha)
    var = 0 + std * z_alpha

    return var

