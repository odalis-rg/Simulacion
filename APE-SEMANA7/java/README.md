# Aguja de Buffon — Java (Maven)

## Requisitos
- JDK 11 o superior.
- Maven 3.6 o superior.

## Ejecución
Desde la carpeta `java/`:

```bash
mvn compile exec:java
```

También puede generarse el paquete compilado con:

```bash
mvn package
```

El programa ejecuta N = 1 000, 10 000, 100 000 y 1 000 000. Cada ejecución reinicia el LCG con semilla 12345, de modo que las muestras son anidadas.

Al terminar, el programa guarda las gráficas (π estimado, error absoluto y tiempo de ejecución) como PNG en `java/graficas/`. Se generan solo con la biblioteca estándar de Java, sin dependencias adicionales.
