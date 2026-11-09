# Generador Congruencial Lineal (LCG)

class LCGGenerator:
    def __init__(self, seed=12345, a=1664525, c=1013904223, m=2**32):
        self.seed = seed
        self.a = a
        self.c = c
        self.m = m

    def generate(self, n=10000):
        x = self.seed
        values = []
        for _ in range(n):
            x = (self.a * x + self.c) % self.m
            values.append((x, x / self.m))
        return values

    def period_theoretical(self):
        # Hull-Dobell: c coprimo con m; a-1 divisible por
        # todos los factores primos de m; y si 4 divide m,
        # entonces 4 divide a-1. Para m=2^32 basta c impar
        # y a congruente con 1 modulo 4.
        if self.m == 2**32 and self.c % 2 == 1 and (self.a - 1) % 4 == 0:
            return self.m
        return None
