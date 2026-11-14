"""Punto de entrada: ejecuta los cuatro tamaños de muestra."""

import math
from .generator import LinearCongruentialGenerator
from .simulator import BuffonSimulator
from .metrics import absolute_error, measure_execution
from .charts import generate_all

SAMPLE_SIZES = [1_000, 10_000, 100_000, 1_000_000]


def main() -> None:
    print("EXPERIMENTO DE LA AGUJA DE BUFFON")
    print(f"L = 1, D = 2 | Semilla = {LinearCongruentialGenerator.DEFAULT_SEED}")
    print(f"π de referencia = {math.pi:.12f}")
    print("-" * 79)
    print(f"{'N':>12} {'Cruces':>12} {'π estimado':>18} {'Error absoluto':>18} {'Tiempo (ms)':>14}")
    print("-" * 79)

    sizes, estimates, errors, times = [], [], [], []

    for n in SAMPLE_SIZES:
        # Reiniciar la semilla en cada N hace que las muestras sean anidadas:
        # las primeras 1 000 agujas son iguales en todas las ejecuciones.
        generator = LinearCongruentialGenerator()
        simulator = BuffonSimulator(generator)
        result, elapsed_ms = measure_execution(lambda: simulator.run(n))
        error = absolute_error(result.pi_estimate)
        sizes.append(result.n)
        estimates.append(result.pi_estimate)
        errors.append(error)
        times.append(elapsed_ms)

        print(
            f"{result.n:12,d} {result.crossings:12,d} "
            f"{result.pi_estimate:18.10f} {error:18.10f} {elapsed_ms:14.3f}"
        )

    print("-" * 79)
    print("Nota: cada tamaño comienza desde la misma semilla para facilitar la comparación.")

    print("\nGENERANDO GRÁFICAS")
    for path in generate_all(sizes, estimates, errors, times):
        print(f"Gráfica guardada en: {path}")


if __name__ == "__main__":
    main()
