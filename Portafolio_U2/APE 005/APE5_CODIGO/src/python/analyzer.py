from statistics import mean, pvariance
from lcg_generator import LCG

class Analyzer:
    def metrics(self, values):
        return {'count': len(values), 'min': min(values), 'max': max(values), 'mean': mean(values), 'variance': pvariance(values)}

    def period(self, seed, limit):
        initial = seed % LCG.M
        state = initial
        for i in range(1, limit + 1):
            state = (LCG.A * state + LCG.C) % LCG.M
            if state == initial:
                return i
        return None

    def theoretical_period(self):
        # Hull-Dobell: c is odd and a-1 is divisible by 4 for modulus 2^32.
        return LCG.M
