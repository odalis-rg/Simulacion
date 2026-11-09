"""Prueba Chi-cuadrado de uniformidad con NumPy y SciPy."""
import numpy as np
from scipy import stats


def chi_square_test(u, k=10, alpha=0.05):
    """Chi-cuadrado de bondad de ajuste a U(0,1) con k intervalos iguales.

    H0: los datos siguen una distribucion uniforme en [0,1).
    Devuelve un diccionario con frecuencias, estadistico, gl, valor critico,
    p-valor y decision.
    """
    u = np.asarray(u)
    n = u.size
    observed, edges = np.histogram(u, bins=k, range=(0.0, 1.0))
    expected = np.full(k, n / k)
    chi2_stat = float(np.sum((observed - expected) ** 2 / expected))
    df = k - 1
    critical = float(stats.chi2.ppf(1 - alpha, df))
    p_value = float(stats.chi2.sf(chi2_stat, df))

    # Verificacion cruzada con la implementacion de SciPy
    scipy_stat, scipy_p = stats.chisquare(observed, expected)

    return {
        "n": n, "k": k, "df": df, "alpha": alpha,
        "edges": edges, "observed": observed, "expected": expected,
        "statistic": chi2_stat, "critical": critical, "p_value": p_value,
        "reject_h0": bool(chi2_stat > critical),
        "scipy_statistic": float(scipy_stat), "scipy_p_value": float(scipy_p),
    }
