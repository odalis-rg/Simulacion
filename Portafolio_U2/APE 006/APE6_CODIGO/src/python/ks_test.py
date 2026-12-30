import numpy as np
from scipy.stats import kstest

class KolmogorovSmirnovTest:
    def run(self, values, alpha=.05):
        result = kstest(values, 'uniform', method='auto')
        return float(result.statistic), float(result.pvalue), result.pvalue < alpha
