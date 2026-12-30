import numpy as np


class GeneradorUniforme:
    """Genera muestras U(0,1) y calcula sus medidas descriptivas."""

    def __init__(self, semilla=None):
        self.rng = np.random.default_rng(semilla)

    def generar(self, cantidad=10_000):
        if cantidad <= 0:
            raise ValueError("La cantidad de datos debe ser mayor que cero.")
        # Se evita incluir exactamente 0 o 1 para facilitar la transformación.
        return self.rng.random(cantidad)

    @staticmethod
    def calcular_estadisticas(muestra):
        return {
            "media": float(np.mean(muestra)),
            "varianza": float(np.var(muestra, ddof=0))
        }
