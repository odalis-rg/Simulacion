"""Punto de entrada de la Practica 6 (Python).

Uso:
    python main.py          # menu interactivo
    python main.py --auto   # ejecuta todo sin menu y guarda las graficas en plots/
"""
import sys
import matplotlib

if "--auto" in sys.argv:
    matplotlib.use("Agg")   # sin ventana grafica

from menu import Menu, run_benchmark, SIZES  # noqa: E402
from lcg_generator import LCGGenerator       # noqa: E402


def main():
    m = Menu()
    if "--auto" in sys.argv:
        m.summary()
        m.all_plots()
    else:
        m.run()


if __name__ == "__main__":
    main()
