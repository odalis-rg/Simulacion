# Práctica 08 – Transformada Inversa

Implementación modular en Python y programación orientada a objetos.

## Requisitos
- Python 3.10 o superior
- NumPy
- Pandas
- Matplotlib

## Instalación en Windows

Abre una terminal dentro de esta carpeta y ejecuta:

```bash
py -m pip install -r requirements.txt
```

## Ejecución

```bash
py main.py
```

El programa genera 10 000 números uniformes U(0,1), aplica la Transformada
Inversa para λ = 0.5, 1.0 y 2.0, calcula estadísticas y guarda resultados.

## Organización

- `main.py`: punto de entrada; solo configura y llama al experimento.
- `generador_uniforme.py`: clase `GeneradorUniforme`.
- `transformada_inversa.py`: clase `TransformadaInversa`.
- `analizador_estadistico.py`: clase `AnalizadorEstadistico`.
- `graficador.py`: clase `Graficador`.
- `experimento.py`: clase coordinadora `ExperimentoTransformadaInversa`.

La lógica está distribuida en clases y módulos. No se implementa todo en un
único archivo.

## Archivos producidos

Dentro de `resultados/` se guardan:
- `muestra_uniforme.csv`
- `muestra_lambda_0.5.csv`, `muestra_lambda_1.0.csv`, `muestra_lambda_2.0.csv`
- `comparacion_estadistica.csv`
- `01_uniforme.png`
- `02_exponencial_lambda_0.5.png`, `02_exponencial_lambda_1.0.png`,
  `02_exponencial_lambda_2.0.png`
- `03_comparacion_lambdas.png`

Se usa semilla 42 para que la ejecución sea reproducible. Puedes cambiarla
en `main.py` si deseas obtener otra muestra.
