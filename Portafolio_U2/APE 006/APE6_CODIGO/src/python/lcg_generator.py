class LCGGenerator:
    def __init__(self, seed=12345, a=1664525, c=1013904223, m=2**32):
        if not 1 < m <= 2**32:
            raise ValueError('m debe estar entre 2 y 2^32')
        self.state, self.a, self.c, self.m = seed % m, a % m, c % m, m

    def generate(self, n):
        values = []
        for _ in range(n):
            self.state = (self.a * self.state + self.c) % self.m
            values.append(self.state / self.m)
        return values
