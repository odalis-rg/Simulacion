"""Prueba de Kolmogorov-Smirnov frente a U(0,1) con NumPy y SciPy."""
import numpy as np
from scipy import stats


def ks_critical_value(n, alpha=0.05):
    """Valor critico de D (exacto para n <= 10000, asintotico si n es mayor)."""
    if n <= 10000:
        return float(stats.kstwo.ppf(1 - alpha, n))
    return float(np.sqrt(-0.5 * np.log(alpha / 2.0)) / np.sqrt(n))


def ks_test(u, alpha=0.05):
    """KS contra U(0,1). Calcula D+, D-, D y el punto x donde ocurre D.

    D+ = max(i/n - x_(i)),  D- = max(x_(i) - (i-1)/n),  D = max(D+, D-)
    """
    x = np.sort(np.asarray(u))
    n = x.size
    i = np.arange(1, n + 1)
    d_plus_arr = i / n - x
    d_minus_arr = x - (i - 1) / n
    d_plus, d_minus = float(d_plus_arr.max()), float(d_minus_arr.max())
    d = max(d_plus, d_minus)

    # Posicion de la maxima diferencia vertical entre Fn y F
    if d_plus >= d_minus:
        idx = int(d_plus_arr.argmax())
        fn_at_d = (idx + 1) / n          # Fn(x) justo en x_(i)
    else:
        idx = int(d_minus_arr.argmax())
        fn_at_d = idx / n                # Fn(x) justo antes de x_(i)
    x_at_d = float(x[idx])

    critical = ks_critical_value(n, alpha)
    ref = stats.kstest(x, "uniform")     # verificacion cruzada con SciPy
    p_value = float(ref.pvalue)

    return {
        "n": n, "alpha": alpha, "x_sorted": x,
        "d_plus": d_plus, "d_minus": d_minus, "d": d,
        "x_at_d": x_at_d, "fn_at_d": float(fn_at_d), "f_at_d": x_at_d,
        "critical": critical, "p_value": p_value,
        "reject_h0": bool(d > critical),
        "scipy_d": float(ref.statistic),
    }
