# Práctica 6 – Validación estadística de números pseudoaleatorios
**Chi-cuadrado y Kolmogorov-Smirnov** · Implementación en Java y en Python

## Contenido
```
Practica6_Simulacion/
├── java/      # POO: model, statistics, ui, Main   (ver java/README_Java.md)
├── python/    # módulos .py + gráficas + menú      (ver abajo)
└── README_General.md
```

## Hipótesis
- H0: los números U = X/m siguen U(0,1).  H1: no siguen U(0,1).  α = 0.05.
- Chi-cuadrado: k = 10 intervalos iguales, E = N/10, gl = k − 1 = 9, valor crítico 16.919.
- KS: D = sup |Fn(x) − x|; valor crítico exacto (N ≤ 10 000) o asintótico c(α)/√N.
- Tamaños: N = 1 000, 10 000, 100 000 y 1 000 000.

## Ejecución rápida en Arch Linux

### Java
```bash
sudo pacman -S jdk-openjdk
cd java
mkdir -p out
javac -encoding UTF-8 -d out src/Main.java src/model/*.java src/statistics/*.java src/ui/*.java
java -cp out Main
```

### Python
```bash
sudo pacman -S python python-virtualenv tk     # tk solo si desea ventanas con plt.show()
cd python
python -m venv venv
source venv/bin/activate          # fish: source venv/bin/activate.fish
pip install -r requirements.txt
python main.py                    # menú interactivo
python main.py --auto             # resumen + todas las gráficas en plots/ (sin menú)
```

## Python: módulos
| Archivo | Función |
|---|---|
| `lcg_generator.py` | LCG vectorizado con NumPy (duplicación por *jump-ahead*, ≈ log2 N pasos) y versión secuencial de verificación |
| `chi_square_test.py` | Chi-cuadrado con `numpy` + `scipy.stats.chi2` (contraste con `scipy.stats.chisquare`) |
| `ks_test.py` | KS manual (D+, D−, D, posición de D) contrastado con `scipy.stats.kstest` |
| `visualizations.py` | (a) histograma vs esperada, (b) CDF empírica vs teórica con D resaltado y zoom, (c) tiempos vs N |
| `menu.py` | Menú, tablas con Pandas y benchmark |
| `main.py` | Punto de entrada |

Las gráficas se guardan siempre en `python/plots/` y el menú permite mostrarlas además en pantalla.
Nota: el LCG vectorizado exige `m ≤ 2^32` (aritmética exacta en `uint64`).

## Resultados de referencia (a=1664525, c=1013904223, m=2^32, semilla=12345)
| N | χ² | p(χ²) | D | Decisión |
|---|---|---|---|---|
| 1 000 | 4.120 | 0.903 | 0.02864 | No se rechaza H0 |
| 10 000 | 14.160 | 0.117 | 0.00596 | No se rechaza H0 |
| 100 000 | 9.160 | 0.423 | 0.00207 | No se rechaza H0 |
| 1 000 000 | 16.023 | 0.066 | 0.00094 | No se rechaza H0 |

Java y Python producen exactamente la misma secuencia y los mismos estadísticos.
Que no se rechace H0 no prueba que el generador sea aleatorio: solo que estas dos pruebas no detectan desviaciones de la uniformidad. No evalúan independencia (para eso: prueba de rachas, autocorrelación, etc.).
