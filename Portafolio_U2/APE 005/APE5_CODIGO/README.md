# APE 05 — Generador Congruencial Lineal

Práctica de Simulación, 5.º ciclo, Carrera de Computación, Universidad Nacional de Loja.

El proyecto genera 10 000 valores por defecto con a=1664525, c=1013904223 y m=2³². La primera observación es X1, calculada desde la semilla X0. Se comparan las primeras 20 observaciones de las semillas 12345 y 54321, se calculan métricas y se generan gráficas. La dispersión muestra pares consecutivos de la semilla base.

## Organización

- `src/python/lcg_generator.py`: generación y normalización.
- `comparator.py`: comparación de secuencias.
- `analyzer.py`: período y métricas.
- `plotter.py`: gráficas.
- `main.py`: CLI y verificación contra Java.
- `src/java/com/simulacion/lcg/`: clases equivalentes, exportación CSV y entrada.
- `out/`: resultados generados localmente, no incluidos en el ZIP.

Requisitos: Python 3.9 o superior, pip y JDK 11 o superior. Ejecute desde la raíz del proyecto.

## Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
java -version
javac -version
New-Item -ItemType Directory -Force out | Out-Null
$files = Get-ChildItem src/java/com/simulacion/lcg/*.java | ForEach-Object { $_.FullName }
javac -d out $files
java -cp out com.simulacion.lcg.Main
python src/python/main.py --java-csv out/java.csv
```

Si PowerShell bloquea la activación: `Set-ExecutionPolicy -Scope Process Bypass`.

## Windows (CMD)

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
java -version
javac -version
if not exist out mkdir out
javac -d out src\java\com\simulacion\lcg\*.java
java -cp out com.simulacion.lcg.Main
python src\python\main.py --java-csv out/java.csv
```

## Linux (bash)

En Ubuntu/Debian, si faltan Python, pip, venv o JDK:

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv openjdk-17-jdk
```

Luego:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
java -version
javac -version
mkdir -p out
javac -d out src/java/com/simulacion/lcg/*.java
java -cp out com.simulacion.lcg.Main
python src/python/main.py --java-csv out/java.csv
```

## Cambiar la semilla y verificar

Ejecute ambos programas con los mismos argumentos:

```bash
java -cp out com.simulacion.lcg.Main --seed 777 --alternate-seed 888 --count 10000
python src/python/main.py --seed 777 --alternate-seed 888 --count 10000 --java-csv out/java.csv
```

En Windows use `python` como arriba. La verificación compara el CSV completo de ambas semillas, no solo las primeras 20. Si falla, Python termina con código 1. Para comparar otras semillas, cambie ambos valores en los dos comandos. Las semillas aceptadas caben en un entero Java de 64 bits; se normalizan módulo 2³². Semillas congruentes módulo 2³² generan la misma secuencia.

Opciones adicionales: `--period-limit 10000` limita los pasos de búsqueda empírica. `--output` indica la ruta del CSV en Java y el directorio de resultados en Python. Los valores CSV son enteros exactos; las gráficas usan U=X/m.

## Período

El análisis empírico busca el retorno a la semilla inicial, sin guardar estados intermedios. No encontrar retorno en 10 000 pasos no demuestra un período infinito ni estima su valor exacto. El período teórico es 2³²=4 294 967 296: c es impar, a−1 es divisible por 4 y el módulo es una potencia de 2, por lo que se cumplen las condiciones de Hull-Dobell para período completo. La media y varianza son poblacionales de los valores enteros generados.
