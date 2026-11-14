"""Métricas de precisión y rendimiento."""

import math
import time
from typing import Callable, Tuple, TypeVar

T = TypeVar("T")


def absolute_error(estimate: float) -> float:
    return abs(math.pi - estimate)


def measure_execution(function: Callable[[], T]) -> Tuple[T, float]:
    """Ejecuta una función y devuelve (resultado, tiempo en milisegundos)."""
    start = time.perf_counter()
    result = function()
    elapsed_ms = (time.perf_counter() - start) * 1000.0
    return result, elapsed_ms
