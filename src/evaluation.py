
def exceptions(returns, var) :
    return returns < var

def evaluate(series, var, alpha, start, end):
    breaches = series[series < var]
    breaches = breaches.loc[start:end]
    test_days = len(var.loc[start:end])
    expected = alpha * test_days
    actual = len(breaches)
    rate = actual / test_days

    return expected, actual, rate