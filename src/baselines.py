
def historical_simulation(returns, alpha, window = 250):

    var = returns.rolling(window).quantile(alpha).shift(1)

    return var

