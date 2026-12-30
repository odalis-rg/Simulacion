from dataclasses import dataclass


@dataclass(frozen=True)
class TargetDistribution:
    power: int

    def __post_init__(self):
        if self.power not in (1, 2):
            raise ValueError('La potencia debe ser 1 o 2')

    @property
    def M(self):
        return self.power + 1

    @property
    def theoretical_efficiency(self):
        return 1 / self.M

    def density(self, x):
        return self.M * x ** self.power

    def acceptance_probability(self, x):
        # g(x)=1 y f(x)/(M*g(x)) = x^power en [0,1].
        return x ** self.power

    @property
    def label(self):
        return f'f(x)={self.M}x^{self.power}'
