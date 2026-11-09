import csv
from pathlib import Path
from lcg_generator import LCGGenerator

N = 10000
RESULTS = Path("../resultados")
RESULTS.mkdir(parents=True, exist_ok=True)

def save_csv(filename, values):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["n", "X(n)", "U(n)"])
        for i, (x, u) in enumerate(values, 1):
            writer.writerow([i, x, f"{u:.12f}"])

def show_table(values, title):
    print(f"\n{title}")
    print(f"{'n':<6}{'X(n)':<20}{'U(n)':<20}")
    for i, (x, u) in enumerate(values[:20], 1):
        print(f"{i:<6}{x:<20}{u:.12f}")

def main():
    generator = LCGGenerator(seed=12345)
    values = generator.generate(N)
    show_table(values, "SECUENCIA PRINCIPAL (semilla 12345)")
    save_csv(RESULTS / "python.csv", values)
    print("\nPeriodo teorico:", generator.period_theoretical())
    print("Valores generados:", len(values))

    generator2 = LCGGenerator(seed=9999)
    values2 = generator2.generate(N)
    show_table(values2, "SECUENCIA ADICIONAL (semilla 9999)")
    save_csv(RESULTS / "python_seed9999.csv", values2)
    print("\nSecuencias iguales:", values == values2)

if __name__ == "__main__":
    main()
