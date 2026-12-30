class LCG:
    A, C, M = 1664525, 1013904223, 2**32

    def __init__(self, seed=12345):
        self.state = seed % self.M

    def generate(self, count):
        values = []
        for _ in range(count):
            self.state = (self.A * self.state + self.C) % self.M
            values.append(self.state)
        return values

    @classmethod
    def normalize(cls, values):
        return [v / cls.M for v in values]
