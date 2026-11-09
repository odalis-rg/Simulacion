"""Menu interactivo por consola para la Practica 6 (Python)."""
import time
import pandas as pd

from lcg_generator import LCGGenerator
from chi_square_test import chi_square_test
from ks_test import ks_test
import visualizations as viz

SIZES = [1_000, 10_000, 100_000, 1_000_000]
ALPHA = 0.05
K = 10

pd.set_option("display.width", 160)
pd.set_option("display.max_columns", 20)


def run_benchmark(gen, sizes=SIZES):
    """Mide (ms) generacion, chi-cuadrado y KS para cada N. Devuelve DataFrame."""
    rows = []
    for n in sizes:
        t0 = time.perf_counter(); u = gen.generate(n); t1 = time.perf_counter()
        c = chi_square_test(u, K, ALPHA); t2 = time.perf_counter()
        k = ks_test(u, ALPHA); t3 = time.perf_counter()
        rows.append({
            "N": n, "chi2": c["statistic"], "chi2_crit": c["critical"], "p_chi2": c["p_value"],
            "H0_chi2": "RECHAZA" if c["reject_h0"] else "ACEPTA",
            "D": k["d"], "D_crit": k["critical"], "p_KS": k["p_value"],
            "H0_KS": "RECHAZA" if k["reject_h0"] else "ACEPTA",
            "gen_ms": (t1 - t0) * 1e3, "chi_ms": (t2 - t1) * 1e3,
            "ks_ms": (t3 - t2) * 1e3, "total_ms": (t3 - t0) * 1e3,
        })
    return pd.DataFrame(rows)


class Menu:
    def __init__(self):
        self.gen = LCGGenerator()
        self.bench = None

    # ---------- utilidades ----------
    def _ask(self, msg):
        try:
            return input(msg).strip()
        except EOFError:
            return None

    def _ask_size(self):
        print("\nTamano de muestra N:")
        for i, n in enumerate(SIZES, 1):
            print(f"  {i}) {n:,}")
        print("  5) Otro valor")
        s = self._ask("Elija: ")
        if s in {"1", "2", "3", "4"}:
            return SIZES[int(s) - 1]
        if s == "5":
            try:
                n = int(self._ask("N (entero >= 10): "))
                if n >= 10:
                    return n
            except (TypeError, ValueError):
                pass
        print("[!] Entrada invalida, se usa N = 1000.")
        return SIZES[0]

    def _ask_show(self):
        s = self._ask("Mostrar tambien en pantalla? (s/N): ")
        return (s or "").lower() in {"s", "si", "y", "yes"}

    # ---------- acciones ----------
    def configure(self):
        print("\nDeje vacio para usar el valor por defecto.")
        try:
            vals = []
            for name, d in [("a", LCGGenerator.DEFAULT_A), ("c", LCGGenerator.DEFAULT_C),
                            ("m", LCGGenerator.DEFAULT_M), ("semilla", LCGGenerator.DEFAULT_SEED)]:
                s = self._ask(f"  {name} [{d}]: ")
                vals.append(int(s) if s else d)
            self.gen = LCGGenerator(*vals)
            self.bench = None
            print("[OK]", self.gen)
        except ValueError as e:
            print("[!] Parametros invalidos:", e)

    def chi(self, n=None, quiet=False):
        n = n or self._ask_size()
        res = chi_square_test(self.gen.generate(n), K, ALPHA)
        if not quiet:
            tabla = pd.DataFrame({
                "Intervalo": [f"[{a:.2f}, {b:.2f}{']' if i == K - 1 else ')'}"
                              for i, (a, b) in enumerate(zip(res["edges"][:-1], res["edges"][1:]))],
                "Observada": res["observed"], "Esperada": res["expected"],
            })
            tabla["(O-E)^2/E"] = (tabla["Observada"] - tabla["Esperada"]) ** 2 / tabla["Esperada"]
            tabla.index = range(1, K + 1)
            print(f"\n=== CHI-CUADRADO | N = {n:,} | gl = {res['df']} | alpha = {ALPHA} ===")
            print(tabla.to_string(float_format=lambda v: f"{v:,.4f}"))
            print(f"\nEstadistico chi2 : {res['statistic']:.6f}   (SciPy: {res['scipy_statistic']:.6f})")
            print(f"Valor critico    : {res['critical']:.4f}")
            print(f"p-valor          : {res['p_value']:.6f}")
            print("DECISION:", "Se RECHAZA H0 (no es uniforme)." if res["reject_h0"]
                  else "NO se rechaza H0 (compatible con U(0,1)).")
        return res

    def ks(self, n=None, quiet=False):
        n = n or self._ask_size()
        res = ks_test(self.gen.generate(n), ALPHA)
        if not quiet:
            t = pd.DataFrame({"Magnitud": ["D+", "D-", "D = max(D+, D-)", "x donde ocurre D",
                                           "D critico", "p-valor", "D (SciPy)"],
                              "Valor": [res["d_plus"], res["d_minus"], res["d"], res["x_at_d"],
                                        res["critical"], res["p_value"], res["scipy_d"]]})
            print(f"\n=== KOLMOGOROV-SMIRNOV | N = {n:,} | alpha = {ALPHA} ===")
            print(t.to_string(index=False, float_format=lambda v: f"{v:.8f}"))
            print("DECISION:", "Se RECHAZA H0 (no es uniforme)." if res["reject_h0"]
                  else "NO se rechaza H0 (compatible con U(0,1)).")
        return res

    def both(self):
        n = self._ask_size()
        self.chi(n)
        self.ks(n)

    def summary(self):
        self.bench = run_benchmark(self.gen)
        cols = ["N", "chi2", "chi2_crit", "p_chi2", "H0_chi2", "D", "D_crit", "p_KS", "H0_KS", "total_ms"]
        print(f"\nRESUMEN ({self.gen}, alpha = {ALPHA})")
        print(self.bench[cols].to_string(index=False, float_format=lambda v: f"{v:,.5f}"))

    def plots_chi(self):
        n = self._ask_size(); show = self._ask_show()
        print("Guardada:", viz.plot_chi_square(self.chi(n, quiet=True), show))

    def plots_ks(self):
        n = self._ask_size(); show = self._ask_show()
        print("Guardada:", viz.plot_ks(self.ks(n, quiet=True), show))

    def plots_times(self, show=None):
        if self.bench is None:
            self.bench = run_benchmark(self.gen)
        show = self._ask_show() if show is None else show
        print(self.bench[["N", "gen_ms", "chi_ms", "ks_ms", "total_ms"]]
              .to_string(index=False, float_format=lambda v: f"{v:,.3f}"))
        print("Guardada:", viz.plot_execution_times(self.bench, show))

    def all_plots(self):
        """Genera y guarda todas las graficas para todos los N."""
        self.bench = run_benchmark(self.gen)
        for n in SIZES:
            u = self.gen.generate(n)
            print("Guardada:", viz.plot_chi_square(chi_square_test(u, K, ALPHA)))
            print("Guardada:", viz.plot_ks(ks_test(u, ALPHA)))
        print("Guardada:", viz.plot_execution_times(self.bench))

    # ---------- bucle principal ----------
    def run(self):
        actions = {"1": self.configure, "2": self.chi, "3": self.ks, "4": self.both,
                   "5": self.summary, "6": self.plots_chi, "7": self.plots_ks,
                   "8": self.plots_times, "9": self.all_plots}
        while True:
            print("\n" + "=" * 66)
            print("  PRACTICA 6 - VALIDACION ESTADISTICA DE NUMEROS PSEUDOALEATORIOS")
            print("  Chi-cuadrado y Kolmogorov-Smirnov (Python)")
            print("=" * 66)
            print(f"  Generador actual: {self.gen}")
            print("-" * 66)
            print("  1) Configurar parametros del LCG (a, c, m, semilla)")
            print("  2) Prueba Chi-cuadrado (tabla)")
            print("  3) Prueba Kolmogorov-Smirnov (tabla)")
            print("  4) Ejecutar ambas pruebas")
            print("  5) Tabla resumen (N = 1000 ... 1000000) con Pandas")
            print("  6) Grafica: histograma Chi-cuadrado vs esperada")
            print("  7) Grafica: CDF empirica vs teorica (KS, resalta D)")
            print("  8) Grafica: tiempos de ejecucion vs N")
            print("  9) Generar TODAS las graficas (se guardan en plots/)")
            print("  0) Salir")
            print("-" * 66)
            opt = self._ask("Opcion: ")
            if opt is None or opt == "0":
                print("\nHasta luego.")
                return
            action = actions.get(opt)
            if action is None:
                print("\n[!] Opcion invalida.")
                continue
            try:
                action()
            except Exception as e:  # el menu nunca debe caerse
                print(f"[!] Error: {e}")
