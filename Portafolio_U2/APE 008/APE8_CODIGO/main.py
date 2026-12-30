from experimento import ExperimentoTransformadaInversa


def main():
    """Punto de entrada: configura y ejecuta el experimento."""
    experimento = ExperimentoTransformadaInversa(
        cantidad=10_000,
        semilla=42,
        tasas=(0.5, 1.0, 2.0),
        carpeta_salida="resultados"
    )
    experimento.ejecutar()


if __name__ == "__main__":
    main()
