from pathlib import Path
import pandas as pd

from generador_uniforme import GeneradorUniforme
from transformada_inversa import TransformadaInversa
from analizador_estadistico import AnalizadorEstadistico
from graficador import Graficador


class ExperimentoTransformadaInversa:
    """Coordina el experimento completo sin concentrar la lógica en main.py."""

    def __init__(self, cantidad=10_000, semilla=42,
                 tasas=(0.5, 1.0, 2.0), carpeta_salida="resultados"):
        self.cantidad = cantidad
        self.tasas = tuple(tasas)
        self.carpeta = Path(carpeta_salida)
        self.carpeta.mkdir(parents=True, exist_ok=True)

        self.generador = GeneradorUniforme(semilla)
        self.transformador = TransformadaInversa()
        self.analizador = AnalizadorEstadistico()
        self.graficador = Graficador(self.carpeta)

    def ejecutar(self):
        uniformes = self.generador.generar(self.cantidad)
        estadisticas_uniformes = self.generador.calcular_estadisticas(uniformes)

        print("\\n=== GENERACIÓN UNIFORME U(0,1) ===")
        print(f"Cantidad de datos: {len(uniformes)}")
        print(f"Primeros 10 valores: {uniformes[:10]}")
        print(f"Media experimental: {estadisticas_uniformes['media']:.6f}")
        print(f"Varianza experimental: {estadisticas_uniformes['varianza']:.6f}")

        self.graficador.histograma_uniforme(uniformes)

        muestras = {}
        resultados = []

        for lambd in self.tasas:
            muestra = self.transformador.generar_exponencial(uniformes, lambd)
            muestras[lambd] = muestra
            resultados.append(self.analizador.analizar(muestra, lambd))

            print(f"\\n=== TRANSFORMADA INVERSA: lambda = {lambd} ===")
            print(f"Primeros 10 valores: {muestra[:10]}")
            print(f"Cantidad de datos: {len(muestra)}")

            self.graficador.histograma_exponencial(muestra, lambd)

            # Archivo con los datos de cada distribución.
            pd.DataFrame({
                "uniforme_U": uniformes,
                "exponencial_X": muestra
            }).to_csv(
                self.carpeta / f"muestra_lambda_{lambd}.csv",
                index=False
            )

        tabla = pd.DataFrame(resultados)
        tabla.to_csv(self.carpeta / "comparacion_estadistica.csv", index=False)
        pd.DataFrame({"uniforme_U": uniformes}).to_csv(
            self.carpeta / "muestra_uniforme.csv", index=False
        )
        self.graficador.comparacion_lambdas(muestras)

        print("\\n=== COMPARACIÓN ESTADÍSTICA ===")
        print(tabla.to_string(index=False, float_format=lambda valor: f"{valor:.6f}"))
        print(f"\\nArchivos y gráficas guardados en: {self.carpeta.resolve()}")

        return tabla
