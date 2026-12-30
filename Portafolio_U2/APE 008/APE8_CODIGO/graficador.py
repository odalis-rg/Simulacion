from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


class Graficador:
    """Construye histogramas y curvas teóricas de las distribuciones."""

    def __init__(self, carpeta_salida="resultados"):
        self.carpeta = Path(carpeta_salida)
        self.carpeta.mkdir(parents=True, exist_ok=True)

    def histograma_uniforme(self, uniformes):
        plt.figure(figsize=(8, 5))
        plt.hist(uniformes, bins=30, density=True, edgecolor="black",
                 alpha=0.75, label="Muestra uniforme")
        plt.axhline(1, linestyle="--", linewidth=2,
                    label="Densidad teórica = 1")
        plt.title("Distribución uniforme U(0,1)")
        plt.xlabel("Valor")
        plt.ylabel("Densidad")
        plt.xlim(0, 1)
        plt.legend()
        plt.tight_layout()
        plt.savefig(self.carpeta / "01_uniforme.png", dpi=150)
        plt.close()

    def histograma_exponencial(self, muestra, lambd):
        limite = max(float(np.max(muestra)), 1.0 / lambd * 5)
        x = np.linspace(0, limite, 500)
        densidad = lambd * np.exp(-lambd * x)

        plt.figure(figsize=(8, 5))
        plt.hist(muestra, bins=45, density=True, edgecolor="black",
                 alpha=0.65, label="Histograma experimental")
        plt.plot(x, densidad, linewidth=2.5,
                 label=f"Densidad teórica (λ={lambd})")
        plt.title(f"Distribución exponencial (λ={lambd})")
        plt.xlabel("Valor de X")
        plt.ylabel("Densidad")
        plt.legend()
        plt.tight_layout()
        plt.savefig(self.carpeta / f"02_exponencial_lambda_{lambd}.png", dpi=150)
        plt.close()

    def comparacion_lambdas(self, muestras):
        fig, axes = plt.subplots(1, len(muestras), figsize=(15, 4.5))
        if len(muestras) == 1:
            axes = [axes]

        for ax, (lambd, muestra) in zip(axes, muestras.items()):
            limite = max(float(np.max(muestra)), 5.0 / lambd)
            x = np.linspace(0, limite, 400)
            ax.hist(muestra, bins=40, density=True, alpha=0.6,
                    edgecolor="black", label="Experimental")
            ax.plot(x, lambd * np.exp(-lambd * x), linewidth=2,
                    label="Teórica")
            ax.set_title(f"λ = {lambd}")
            ax.set_xlabel("X")
            ax.set_ylabel("Densidad")
            ax.legend()

        fig.suptitle("Comparación de distribuciones exponenciales")
        fig.tight_layout()
        fig.savefig(self.carpeta / "03_comparacion_lambdas.png", dpi=150)
        plt.close(fig)
