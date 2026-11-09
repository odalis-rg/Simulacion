import csv
from pathlib import Path

RESULTS = Path("../resultados")

def read_csv(filename):
    with open(filename, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def compare():
    python_data = read_csv(RESULTS / "python.csv")
    java_data = read_csv(RESULTS / "java.csv")

    if len(python_data) != len(java_data):
        print("Las cantidades de datos son diferentes.")
        return False

    print("\nCOMPARACION PYTHON VS JAVA (primeras 20 observaciones)")
    print(f"{'n':<6}{'X Python':<20}{'X Java':<20}{'U Python':<20}{'U Java':<20}")
    for p, j in zip(python_data[:20], java_data[:20]):
        print(f"{p['n']:<6}{p['X(n)']:<20}{j['X(n)']:<20}{p['U(n)']:<20}{j['U(n)']:<20}")

    equal = all(p["X(n)"] == j["X(n)"] for p, j in zip(python_data, java_data))
    print("\n¿Secuencias iguales?:", equal)

    with open(RESULTS / "comparacion.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["n", "X_python", "U_python", "X_java", "U_java", "coincide"])
        for p, j in zip(python_data, java_data):
            writer.writerow([p["n"], p["X(n)"], p["U(n)"], j["X(n)"], j["U(n)"], p["X(n)"] == j["X(n)"]])
    return equal

if __name__ == "__main__":
    import csv
    compare()
