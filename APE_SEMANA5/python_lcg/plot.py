from pathlib import Path
import matplotlib.pyplot as plt
from lcg_generator import LCGGenerator

N = 10000
RESULTS = Path("../resultados")
RESULTS.mkdir(parents=True, exist_ok=True)

main_values = LCGGenerator(seed=12345).generate(N)
seed_values = LCGGenerator(seed=9999).generate(N)

observations = range(1, N + 1)
u_main = [row[1] for row in main_values]
u_seed = [row[1] for row in seed_values]

plt.figure(figsize=(12, 5))
plt.plot(observations, u_main, linewidth=0.7, label="Semilla 12345")
plt.title("Generador Congruencial Lineal - Python")
plt.xlabel("Observacion")
plt.ylabel("U(n)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig(RESULTS / "grafica_python.png", dpi=150)
plt.show()

plt.figure(figsize=(12, 5))
plt.plot(observations, u_main, linewidth=0.7, label="Semilla 12345")
plt.plot(observations, u_seed, linewidth=0.7, label="Semilla 9999")
plt.title("Comparacion de secuencias LCG")
plt.xlabel("Observacion")
plt.ylabel("U(n)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig(RESULTS / "comparacion_python.png", dpi=150)
plt.show()
