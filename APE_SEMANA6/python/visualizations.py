"""Graficas (Matplotlib/Seaborn) para la Practica 6.

Todas las funciones guardan la figura en la carpeta plots/ y opcionalmente
la muestran en pantalla (show=True).
"""
import os
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns

PLOTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plots")
sns.set_theme(style="whitegrid", context="notebook")


def _finish(fig, filename, show):
    os.makedirs(PLOTS_DIR, exist_ok=True)
    path = os.path.join(PLOTS_DIR, filename)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    if show:
        plt.show()
    plt.close(fig)
    return path


def plot_chi_square(res, show=False):
    """Histograma de frecuencias observadas vs frecuencia esperada."""
    k, edges = res["k"], res["edges"]
    centers = (edges[:-1] + edges[1:]) / 2
    width = edges[1] - edges[0]
    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.bar(centers, res["observed"], width=width * 0.92, color=sns.color_palette("Blues_d")[3],
           edgecolor="white", label="Frecuencia observada")
    ax.axhline(res["expected"][0], color="crimson", ls="--", lw=2.2,
               label=f"Frecuencia esperada = N/k = {res['expected'][0]:,.0f}")
    for xc, o in zip(centers, res["observed"]):
        ax.text(xc, o, f"{o:,}", ha="center", va="bottom", fontsize=8)
    lo = min(res["observed"].min(), res["expected"][0])
    hi = max(res["observed"].max(), res["expected"][0])
    pad = max((hi - lo) * 0.6, hi * 0.01)
    ax.set_ylim(max(0, lo - pad), hi + pad)   # eje recortado: se aprecian las diferencias
    ax.set_xticks(edges)
    ax.set_xlabel("Intervalo de U(0,1)")
    ax.set_ylabel("Frecuencia (eje Y recortado para apreciar diferencias)")
    veredicto = "Se rechaza H0" if res["reject_h0"] else "No se rechaza H0"
    ax.set_title(f"Chi-cuadrado  |  N = {res['n']:,}  |  chi2 = {res['statistic']:.3f} "
                 f"(critico {res['critical']:.3f}, gl = {res['df']})\n{veredicto}  (p = {res['p_value']:.4f})")
    ax.legend(loc="upper right")
    return _finish(fig, f"chi_cuadrado_N{res['n']}.png", show)


def plot_ks(res, show=False, max_points=3000):
    """CDF empirica Fn(x) vs CDF teorica F(x)=x, resaltando la diferencia D."""
    x = res["x_sorted"]
    n = x.size
    # Submuestreo para graficar rapido (siempre se conserva el punto de D)
    idx = np.unique(np.linspace(0, n - 1, min(n, max_points)).astype(int))
    xs = x[idx]
    fn = (idx + 1) / n

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.step(xs, fn, where="post", color=sns.color_palette("deep")[0], lw=2, label="CDF empirica $F_n(x)$")
    ax.plot([0, 1], [0, 1], color="crimson", ls="--", lw=2, label="CDF teorica $F(x)=x$")

    xd, fd, fnd = res["x_at_d"], res["f_at_d"], res["fn_at_d"]
    ax.vlines(xd, min(fd, fnd), max(fd, fnd), color="black", lw=3.5, zorder=5,
              label=f"D = {res['d']:.5f}")
    ax.scatter([xd, xd], [fd, fnd], color="gold", edgecolor="black", s=70, zorder=6)
    ax.annotate(f"D = {res['d']:.5f}\n(x = {xd:.4f})", xy=(xd, (fd + fnd) / 2),
                xytext=(xd + 0.08, (fd + fnd) / 2 - 0.15),
                arrowprops=dict(arrowstyle="->", color="black"), fontsize=10,
                bbox=dict(boxstyle="round", fc="lightyellow", ec="black"))
    # Recuadro de zoom alrededor de D (con D tan pequena, se aprecia mejor)
    w = 0.04
    sel = (x >= xd - w) & (x <= xd + w)
    if sel.sum() > 1:
        ins = ax.inset_axes([0.55, 0.06, 0.4, 0.36])
        xi = x[sel]
        ins.step(xi, (np.nonzero(sel)[0] + 1) / n, where="post", color=sns.color_palette("deep")[0], lw=2)
        ins.plot([xd - w, xd + w], [xd - w, xd + w], color="crimson", ls="--", lw=2)
        ins.vlines(xd, min(fd, fnd), max(fd, fnd), color="black", lw=3)
        ins.scatter([xd, xd], [fd, fnd], color="gold", edgecolor="black", s=45, zorder=6)
        ins.set_xlim(xd - w, xd + w)
        ins.set_ylim(min(fd, fnd) - w, max(fd, fnd) + w)
        ins.set_title("Zoom en D", fontsize=9)
        ins.tick_params(labelsize=7)
        ax.indicate_inset_zoom(ins, edgecolor="gray")
    veredicto = "Se rechaza H0" if res["reject_h0"] else "No se rechaza H0"
    ax.set_title(f"Kolmogorov-Smirnov  |  N = {n:,}\nD = {res['d']:.5f}  vs  D critico = "
                 f"{res['critical']:.5f}  ->  {veredicto}")
    ax.set_xlabel("x")
    ax.set_ylabel("Probabilidad acumulada")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.02)
    ax.legend(loc="upper left")
    return _finish(fig, f"ks_cdf_N{n}.png", show)


def plot_execution_times(df, show=False):
    """Tiempos de ejecucion (ms) segun N. df: columnas N, gen_ms, chi_ms, ks_ms, total_ms."""
    long = df.melt(id_vars="N", value_vars=["gen_ms", "chi_ms", "ks_ms", "total_ms"],
                   var_name="Etapa", value_name="ms")
    nombres = {"gen_ms": "Generacion LCG", "chi_ms": "Chi-cuadrado",
               "ks_ms": "Kolmogorov-Smirnov", "total_ms": "Total"}
    long["Etapa"] = long["Etapa"].map(nombres)
    fig, ax = plt.subplots(figsize=(9, 5.5))
    sns.lineplot(data=long, x="N", y="ms", hue="Etapa", style="Etapa", markers=True,
                 dashes=False, linewidth=2.2, markersize=9, ax=ax)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xticks(df["N"])
    ax.set_xticklabels([f"{int(v):,}" for v in df["N"]])
    ax.set_xlabel("Tamano de muestra N (escala log)")
    ax.set_ylabel("Tiempo de ejecucion [ms] (escala log)")
    ax.set_title("Tiempos de ejecucion segun el tamano de muestra (Python/NumPy)")
    return _finish(fig, "tiempos_ejecucion.png", show)
