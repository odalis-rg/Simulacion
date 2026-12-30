"""Modelo y lógica de simulación del experimento de la aguja de Buffon."""

from dataclasses import dataclass
from .generator import LinearCongruentialGenerator


@dataclass(frozen=True)
class SimulationResult:
    n: int
    crossings: int
    pi_estimate: float


class BuffonSimulator:
    NEEDLE_LENGTH = 1.0
    LINE_DISTANCE = 2.0

    def __init__(self, generator: LinearCongruentialGenerator) -> None:
        self.generator = generator

    def _random_sine(self) -> float:
        """
        Genera sin(theta) sin usar pi ni funciones trigonométricas.
        El rechazo consume dos estados del LCG por cada intento.
        """
        while True:
            u = self.generator.next_float()
            v = self.generator.next_float()
            radius_squared = u * u + v * v
            if 0.0 < radius_squared <= 1.0:
                return v / (radius_squared ** 0.5)
            # El punto (0, 0) también se rechaza para evitar división por cero.

    def run(self, n: int) -> SimulationResult:
        if n <= 0:
            raise ValueError("N debe ser un entero positivo.")

        crossings = 0
        half_length = self.NEEDLE_LENGTH / 2.0

        for _ in range(n):
            # Distancia del centro a la recta más cercana: U(0, D/2).
            x = self.generator.next_float()
            sine = self._random_sine()

            if x <= half_length * sine:
                crossings += 1

        estimate = (n / crossings) if crossings else float("inf")
        return SimulationResult(n, crossings, estimate)
