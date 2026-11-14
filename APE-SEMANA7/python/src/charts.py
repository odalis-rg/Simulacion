"""Generación de gráficas de los resultados del experimento de Buffon."""

import math
from pathlib import Path
from typing import List

import matplotlib

matplotlib.use("Agg")  # Sin ventana: solo guarda archivos PNG.
import matplotlib.pyplot as plt

# Carpeta python/graficas (junto a src/).
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "graficas"


def _prepare_output_dir() -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    return OUTPUT_DIR


def _style_axes(ax, title: str, y_label: str) -> None:
    ax.set_title(title, fontsize=12, fontweight="bold")
    ax.set_xlabel("Tamaño de muestra N")
    ax.set_ylabel(y_label)
    ax.set_xscale("log")
    ax.set_xticks([])
    ax.margins(y=0.15)
    ax.grid(True, which="both", linestyle="--", alpha=0.4)


def _set_n_ticks(ax, sizes: List[int]) -> None:
    ax.set_xticks(sizes)
    ax.set_xticklabels([f"{n:,}".replace(",", " ") for n in sizes])
    ax.minorticks_off()


def plot_pi_estimates(sizes: List[int], estimates: List[float]) -> Path:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(sizes, estimates, marker="o", color="#1f77b4", label="π estimado")
    ax.axhline(math.pi, color="#d62728", linestyle="--", label=f"π real = {math.pi:.6f}")
    for n, value in zip(sizes, estimates):
        ax.annotate(f"{value:.5f}", (n, value), textcoords="offset points",
                    xytext=(0, 8), ha="center", fontsize=8)
    _style_axes(ax, "Convergencia de la estimación de π (Python)", "π estimado")
    _set_n_ticks(ax, sizes)
    ax.legend()
    path = _prepare_output_dir() / "pi_estimado.png"
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def plot_absolute_errors(sizes: List[int], errors: List[float]) -> Path:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(sizes, errors, marker="s", color="#2ca02c")
    for n, value in zip(sizes, errors):
        ax.annotate(f"{value:.5f}", (n, value), textcoords="offset points",
                    xytext=(0, 8), ha="center", fontsize=8)
    _style_axes(ax, "Error absoluto frente a N (Python)", "Error absoluto |π − π estimado|")
    ax.set_yscale("log")
    _set_n_ticks(ax, sizes)
    path = _prepare_output_dir() / "error_absoluto.png"
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def plot_execution_times(sizes: List[int], times_ms: List[float]) -> Path:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(sizes, times_ms, marker="^", color="#ff7f0e")
    for n, value in zip(sizes, times_ms):
        ax.annotate(f"{value:.1f} ms", (n, value), textcoords="offset points",
                    xytext=(0, 8), ha="center", fontsize=8)
    _style_axes(ax, "Tiempo de ejecución frente a N (Python)", "Tiempo (ms)")
    ax.set_yscale("log")
    _set_n_ticks(ax, sizes)
    path = _prepare_output_dir() / "tiempo_ejecucion.png"
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def generate_all(sizes: List[int], estimates: List[float],
                 errors: List[float], times_ms: List[float]) -> List[Path]:
    """Genera las tres gráficas y devuelve las rutas de los archivos."""
    return [
        plot_pi_estimates(sizes, estimates),
        plot_absolute_errors(sizes, errors),
        plot_execution_times(sizes, times_ms),
    ]
