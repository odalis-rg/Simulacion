# Resolución teórica – Práctica 08

## Objetivo
Implementar el método de Transformada Inversa para generar variables aleatorias
con distribuciones específicas, generar variables uniformes y exponenciales y
comparar las muestras obtenidas con sus distribuciones teóricas.

## Fundamento matemático

La Transformada Inversa parte de una variable uniforme U en (0,1) y utiliza
la inversa de la función de distribución acumulada:

X = F_X^(-1)(U)

Para la distribución exponencial:

- Densidad: f(x) = λ e^(-λx), para x ≥ 0.
- Acumulada: F(x) = 1 - e^(-λx).
- Inversa: X = -ln(1-U)/λ.
- Media teórica: E[X] = 1/λ.
- Varianza teórica: Var(X) = 1/λ².

El parámetro λ debe ser mayor que cero. En el código se calcula la varianza
poblacional de la muestra (divisor N), para compararla con la varianza teórica.

## Valores teóricos esperados

| λ | Media teórica | Varianza teórica |
|---:|---:|---:|
| 0.5 | 2.00 | 4.00 |
| 1.0 | 1.00 | 1.00 |
| 2.0 | 0.50 | 0.25 |

Las medias y varianzas experimentales y sus errores se calculan al ejecutar
el programa y se guardan en `resultados/comparacion_estadistica.csv`.

## Preguntas de control

### 1. ¿Por qué es necesario generar primero números aleatorios uniformes para aplicar el método de la Transformada Inversa?
Porque el método utiliza una variable uniforme U(0,1) como entrada. Al pasarla
por la función inversa de la distribución acumulada deseada, se obtiene una
variable que sigue esa distribución.

### 2. ¿Qué relación existe entre la función de distribución acumulada y su función inversa?
La función acumulada asigna a cada valor x la probabilidad de que X sea menor o
igual que x. Su inversa permite obtener el valor x correspondiente a una
probabilidad U. Por eso se utiliza X = F^(-1)(U).

### 3. ¿Por qué la distribución exponencial presenta una mayor concentración de valores cerca de cero?
Porque su densidad f(x) = λe^(-λx) es máxima en x = 0 y disminuye conforme
aumenta x. Por tanto, los valores pequeños son más frecuentes que los grandes.

### 4. ¿Qué sucede con la media y la varianza cuando aumenta el parámetro λ?
Ambas disminuyen: la media es 1/λ y la varianza es 1/λ². Al aumentar λ, la
muestra se concentra más cerca de cero.

### 5. ¿Por qué existen diferencias entre las medidas estadísticas experimentales y las teóricas?
Porque se trabaja con una muestra finita de números pseudoaleatorios. La
variabilidad muestral hace que la media y la varianza calculadas no coincidan
exactamente con sus valores teóricos. Con más observaciones suelen aproximarse.

### 6. ¿Qué ventajas ofrece el método de la Transformada Inversa frente a la generación directa de variables aleatorias?
Permite generar variables de una distribución a partir de uniformes cuando se
conoce su función de distribución acumulada inversa. Además, hace explícita la
transformación matemática y facilita implementar distintas distribuciones.

### 7. ¿En qué situaciones reales podría utilizarse una distribución exponencial para modelar tiempos de espera?
Puede utilizarse para modelar tiempos entre llegadas independientes que ocurren
a una tasa promedio constante, por ejemplo, el tiempo entre llamadas que recibe
un centro de atención o entre solicitudes que llegan a un servidor, bajo los
supuestos del modelo exponencial.

## Interpretación esperada
- Para λ = 0.5, la media teórica es 2 y la varianza es 4; los valores tienden a
  estar más dispersos.
- Para λ = 1, la media y la varianza teóricas son 1.
- Para λ = 2, la media teórica es 0.5 y la varianza es 0.25; los valores se
  concentran más cerca de cero.
- Los histogramas deben aproximarse a las curvas de densidad teórica, aunque
  no coincidirán perfectamente por tratarse de muestras aleatorias finitas.

## Nota de implementación
Se reutiliza la misma muestra uniforme para transformar cada uno de los tres
valores de λ. Esto permite comparar cómo cambia la distribución al modificar
λ manteniendo constantes los números U de entrada.
