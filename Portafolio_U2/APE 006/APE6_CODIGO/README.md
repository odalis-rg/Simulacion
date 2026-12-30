# APE-06 — Validación estadística

Se generan valores LCG normalizados en [0,1) y se contrasta H0: distribución U(0,1), con α=0.05. Chi-cuadrado usa 10 intervalos equiprobables, 9 grados de libertad y frecuencia esperada N/10. KS compara la FDA empírica con F(x)=x. Se rechaza H0 si p < 0.05; no rechazarla no demuestra independencia ni aleatoriedad perfecta.

## Estructura
- src/python: generador, pruebas, benchmark, gráfica FDA y CLI.
- src/java/com/simulacion/validacion: generador, pruebas, benchmark y CLI.
- docs: carpeta reservada, sin informe.

## Windows (PowerShell)
Desde la carpeta extraída:
```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python src/python/main.py --benchmark
New-Item -ItemType Directory -Force out
javac -d out src/java/com/simulacion/validacion/*.java
java -cp out com.simulacion.validacion.Main --benchmark
```
En CMD sustituir `src/java/com/simulacion/validacion/*.java` por `src\java\com\simulacion\validacion\*.java` y usar `.venv\Scripts\python.exe`. Se recomienda JDK 17 o superior y Python 3.9 o superior.

## Linux (bash)
Instalar Python 3, pip, soporte venv y JDK 17. En Debian/Ubuntu:
```bash
sudo apt install python3 python3-pip python3-venv openjdk-17-jdk
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python src/python/main.py --benchmark
mkdir -p out
javac -d out src/java/com/simulacion/validacion/*.java
java -cp out com.simulacion.validacion.Main --benchmark
```

## Cambiar parámetros
Ambos CLI aceptan `--seed`, `--a`, `--c`, `--m`, `--n` y `--output`. Ejemplo: añadir `--seed 54321 --n 10000`. El módulo admite 2 hasta 2^32; coeficientes y semilla se reducen módulo m. Ambos usan X(i+1)=(a Xi+c) mod m y U=Xi/m. Python usa enteros arbitrarios y Java conserva el residuo unsigned de 64 bits.

## Resultados y comparación
La gráfica Python queda en `results/ks_ecdf.png`. Los benchmarks escriben `results/python_benchmark.csv` y `results/java_benchmark.csv` para N=1000, 10000, 100000 y 1000000. La salida estándar incluye frecuencias observadas, esperada, estadístico, p y decisión. Construya la tabla comparativa uniendo CSV por N y configuración: N, χ², p χ², D, p KS, segundos Python y segundos Java. Los tiempos miden solo generación con reloj monotónico, una corrida por tamaño y reinicio de semilla; repita en el mismo equipo y compare medianas para resultados más estables. No se incluye tiempo de arranque ni gráfica.

Python usa SciPy: supervivencia χ² y KS con selección automática de método (exacto/asintótico según tamaño). Java usa recurrencia de gamma incompleta para χ² con aproximación de erf y serie asintótica corregida para KS: z=(√N+0.12+0.11/√N)D, p≈2 Σ (-1)^(k-1) exp(-2k²z²). Por tanto, los estadísticos deben coincidir salvo redondeo, mientras los p-valores KS pueden diferir ligeramente, especialmente para muestras pequeñas. Los p-valores suponen observaciones continuas e independientes; el LCG es determinista. Para verificar secuencias con los mismos parámetros, compare resultados por N y semilla; las pruebas no sustituyen una comparación directa valor por valor.
