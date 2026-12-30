import numpy as np


class TransformadaInversa:
    """Convierte una muestra uniforme en una muestra exponencial."""

    @staticmethod
    def generar_exponencial(uniformes, lambd):
        if lambd <= 0:
            raise ValueError("Lambda debe ser mayor que cero.")
        uniformes = np.asarray(uniformes, dtype=float)
        if np.any((uniformes < 0) | (uniformes >= 1)):
            raise ValueError("Los valores uniformes deben estar en [0, 1).")

        return -np.log1p(-uniformes) / lambd
