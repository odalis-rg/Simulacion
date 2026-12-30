# Simulación Monte Carlo: Aguja de Buffon

El proyecto contiene dos implementaciones independientes y reproducibles:
- `python/`: Python modular, sin dependencias externas.
- `java/`: Java modular con Maven.

Ambas implementaciones usan los mismos parámetros LCG y el mismo orden de consumo:
1. Un valor pseudoaleatorio para la distancia `x`.
2. Dos valores para el punto `(u, v)` del método de rechazo.
3. Si `u² + v²` no pertenece al disco unitario del primer cuadrante, se consumen otros dos valores y se repite.

Se acepta únicamente `0 < u² + v² <= 1`, porque en el origen la expresión del seno no está definida. El estimador para L=1 y D=2 es `π ≈ N/C`.

Cada tamaño de muestra inicia desde la semilla 12345. Así, los experimentos son reproducibles y anidados. Los tiempos dependen del equipo y de la carga del sistema.
