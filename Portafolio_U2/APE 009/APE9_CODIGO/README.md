# APE 09 — Aceptación-rechazo

Simulación de variables aleatorias mediante el método de Von Neumann. Se usa la propuesta uniforme g(x)=1 en [0,1].

| Densidad | M | Regla de aceptación | Eficiencia teórica |
|---|---:|---|---:|
| f(x)=2x | 2 | U <= X | 50 % |
| f(x)=3x² | 3 | U <= X² | 33,33 % |

La eficiencia es 1/M porque la probabilidad media de aceptar un candidato es la integral de f(x)/M en [0,1]. Se usan N candidatos, no N aceptados. Cada simulación genera nuevos candidatos. Se corrigieron las erratas de soporte y porcentaje de la guía según el enunciado de esta práctica.

## Estructura

- `src/python/`: distribuciones, muestreo, eficiencia, gráficas y entrada.
- `src/java/com/simulacion/rechazo/`: implementación equivalente y reporte.
- `requirements.txt`: dependencias Python. SciPy está incluido como dependencia solicitada, aunque las gráficas y el muestreo no lo necesitan.
- `docs/.gitkeep`: marcador del directorio de documentación.
- `output/`: resultados generados al ejecutar, excluidos de Git y del ZIP inicial.

## Windows (PowerShell)

Desde la carpeta del proyecto descomprimido, con Python 3.9+ y JDK 11+ instalados:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src\python\main.py
New-Item -ItemType Directory -Force build
javac -encoding UTF-8 -d build src\java\com\simulacion\rechazo\*.java
java -cp build com.simulacion.rechazo.Main
```

## Windows (CMD)

```cmd
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe src\python\main.py
mkdir build
javac -encoding UTF-8 -d build src\java\com\simulacion\rechazo\*.java
java -cp build com.simulacion.rechazo.Main
```

## Linux (bash)

Instalar Python, pip, venv y JDK si faltan. En Debian/Ubuntu:

```bash
sudo apt install python3 python3-pip python3-venv default-jdk
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python src/python/main.py
mkdir -p build
javac -encoding UTF-8 -d build src/java/com/simulacion/rechazo/*.java
java -cp build com.simulacion.rechazo.Main
```

## Personalización

Python:

```bash
python src/python/main.py --seed 54321 --sizes 1000 5000 10000 --no-plots
```

Java:

```bash
java -cp build com.simulacion.rechazo.Main --seed 54321 --sizes 1000 5000 10000
```

Python acepta `--output output/python` y Java `--output output/java`. Python guarda dos PNG por distribución y tamaño: histograma con densidad teórica y puntos aceptados/rechazados con la curva umbral. No abre ventanas. `--no-plots` omite las gráficas.

## Cómo leer la tabla

Para cada N aparecen aceptados, rechazados, eficiencia experimental y teórica. La suma de aceptados y rechazados debe ser N. Compare el porcentaje experimental con 50 % o 33,33 %; no se espera coincidencia exacta por el azar. El CSV también incluye la diferencia en puntos porcentuales. Ambas distribuciones tienen tres filas con los tamaños predeterminados.

Python usa NumPy y Java usa `java.util.Random`; implementan el mismo método, pero no producen los mismos números aleatorios ni necesariamente los mismos conteos para igual semilla. Compare tendencias, no igualdad exacta. La semilla predeterminada es 12345.
