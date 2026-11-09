# Práctica 6 – Versión Java

Validación estadística de un LCG con **Chi-cuadrado** y **Kolmogorov-Smirnov**.

## Estructura
```
src/
├── model/LCGGenerator.java            # X_{n+1} = (a·X_n + c) mod m
├── statistics/ChiSquareTest.java      # 10 intervalos, gl = 9, alpha = 0.05
├── statistics/KolmogorovSmirnovTest.java  # D = max(D+, D-)
├── ui/ConsoleMenu.java                # menú interactivo
└── Main.java
```

## Requisitos (Arch Linux)
```bash
sudo pacman -S jdk-openjdk        # o jdk17-openjdk / jdk21-openjdk
java -version && javac -version
```

## Compilar
Desde la carpeta `java/`:
```bash
mkdir -p out
javac -encoding UTF-8 -d out src/Main.java src/model/*.java src/statistics/*.java src/ui/*.java
```

## Ejecutar
```bash
java -cp out Main
```

## Parámetros por defecto del LCG
`a = 1664525`, `c = 1013904223`, `m = 2^32`, semilla `12345` (Numerical Recipes).
Se pueden cambiar desde la opción 1 del menú (debe cumplirse `a·(m-1)+c < 2^63`).

## Menú
1. Configurar a, c, m, semilla · 2. Chi-cuadrado · 3. KS · 4. Ambas · 5. Resumen para N = 10^3…10^6 con tiempos · 6. Primeros 10 números · 0. Salir

## Interpretación
- **Chi-cuadrado**: se rechaza H0 si χ² > χ²(0.95, 9) = 16.919.
- **KS**: se rechaza H0 si D > c(α)/√N, con c(0.05) ≈ 1.358.
- El p-valor de χ² se calcula con la gamma incompleta regularizada y el de KS con la serie asintótica de Kolmogorov (sin librerías externas).
