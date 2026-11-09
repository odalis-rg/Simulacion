# Práctica 05: Generador Congruencial Lineal (LCG)

Proyecto modular en Python y Java para implementar el método LCG, generar 10 000 valores, normalizarlos, exportar CSV, comparar secuencias y graficar resultados.

## Modelo matemático

X(n+1) = (a * X(n) + c) mod m  
U(n) = X(n) / m

| Parámetro | Valor |
|---|---:|
| a | 1664525 |
| c | 1013904223 |
| m | 4294967296 (2^32) |
| Semilla principal | 12345 |
| Semilla adicional | 9999 |
| N | 10000 |

## Estructura

```text
Practica05_LCG/
├── python_lcg/
│   ├── lcg_generator.py
│   ├── main.py
│   ├── compare.py
│   ├── plot.py
│   └── requirements.txt
├── java_lcg/
│   ├── src/
│   │   ├── LCGGenerator.java
│   │   ├── Main.java
│   │   └── ComparatorLCG.java
│   └── Makefile
├── resultados/
└── README.md
```

## Requisitos Linux

- Python 3
- pip
- Java JDK (incluye `javac`)
- Matplotlib

Comprueba Java:

```bash
java -version
javac -version
```

## Python: instalación y ejecución

Desde la raíz del proyecto:

```bash
cd python_lcg
python3 -m pip install -r requirements.txt
python3 main.py
python3 plot.py
python3 compare.py
```

`main.py` genera `python.csv` y `python_seed9999.csv`. `plot.py` genera las gráficas PNG. `compare.py` compara los CSV de Python y Java; por eso ejecútalo después de correr ambos programas.

## Java: compilación y ejecución

Desde la raíz del proyecto:

```bash
cd java_lcg
make
make run
```

Comparación de los archivos CSV:

```bash
make compare
```

Limpiar los archivos compilados:

```bash
make clean
```

## Resultados

Los CSV se guardan en `resultados/`:

- `python.csv`: 10 000 observaciones Python, semilla 12345.
- `python_seed9999.csv`: secuencia Python con semilla 9999.
- `java.csv`: 10 000 observaciones Java, semilla 12345.
- `java_seed9999.csv`: secuencia Java con semilla 9999.
- `comparacion.csv`: comparación fila a fila de Python y Java.
- `grafica_python.png`: secuencia normalizada de Python.
- `comparacion_python.png`: gráfica de las dos semillas.

Cada CSV tiene las columnas `n`, `X(n)` y `U(n)`.

## Análisis del período

Para el LCG mixto, el teorema de Hull-Dobell establece período completo `m` cuando:

1. `gcd(c,m)=1`.
2. `a-1` es divisible por cada factor primo de `m`.
3. Si `m` es divisible por 4, `a-1` también es divisible por 4.

Aquí `m=2^32`, `c` es impar y `a-1=1664524` es divisible por 4. Por tanto, el período teórico es:

`T = 2^32 = 4294967296`

La práctica genera 10 000 valores, por lo que no recorre el período completo. El período se determina mediante las condiciones matemáticas, no por esperar a que la secuencia repita su estado.

## Comparación Python-Java

Ejecuta primero `python_lcg/main.py` y luego `java_lcg` con `make run`. Después corre `python3 compare.py` desde `python_lcg/`.

La comparación verifica los valores enteros `X(n)` de todas las observaciones y muestra las primeras 20 filas. Los valores `U(n)` se exportan con 12 decimales.

Java usa `long` para el cálculo `(a*x+c)` y `double` para la normalización.

## Conclusiones

- Python y Java implementan la misma recurrencia y, con la misma semilla y parámetros, deben producir la misma secuencia.
- La normalización transforma los enteros a valores en el intervalo `[0,1)`.
- Cambiar la semilla modifica la secuencia inicial.
- Los parámetros seleccionados cumplen Hull-Dobell y tienen período teórico completo `2^32`.
- La modularización separa el algoritmo, la ejecución, la comparación y la visualización.
