import numpy as np
from scipy.stats import chi2

class ChiSquareTest:
    def run(self, values, alpha=.05):
        observed, _ = np.histogram(values, bins=np.linspace(0, 1, 11))
        expected = len(values) / 10
        statistic = float(np.sum((observed - expected)**2 / expected))
        p = float(chi2.sf(statistic, 9))
        return observed, expected, statistic, p, p < alpha
