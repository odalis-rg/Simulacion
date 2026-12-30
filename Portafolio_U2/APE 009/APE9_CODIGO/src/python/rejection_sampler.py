from dataclasses import dataclass
import numpy as np


@dataclass
class SimulationResult:
    distribution: object
    candidates: np.ndarray
    uniforms: np.ndarray
    accepted_mask: np.ndarray

    @property
    def accepted(self):
        return self.candidates[self.accepted_mask]

    @property
    def rejected(self):
        return self.candidates[~self.accepted_mask]


class RejectionSampler:
    def __init__(self, seed=12345):
        self.rng = np.random.default_rng(seed)

    def sample(self, distribution, n):
        if n <= 0:
            raise ValueError('N debe ser positivo')
        x = self.rng.random(n)
        u = self.rng.random(n)
        return SimulationResult(distribution, x, u,
                                u <= distribution.acceptance_probability(x))
