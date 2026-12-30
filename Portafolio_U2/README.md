# Portafolio_U2

Universidad Nacional de Loja · Carrera de Computación · 5.º ciclo

Este repositorio reúne las prácticas académicas de Simulación. Cada APE contiene su informe en PDF y una carpeta de código con su documentación y archivos de ejecución. La organización original de los proyectos se conserva.

## Índice de prácticas

| Práctica | Tema | Informe | Código y documentación |
|---|---|---|---|
| APE 005 | Generador congruencial lineal (LCG) | [PDF](APE%20005/INFORME%20APE5.pdf) | [Código](APE%20005/APE5_CODIGO/) · [README](APE%20005/APE5_CODIGO/README.md) |
| APE 006 | Validación estadística | [PDF](APE%20006/INFORME%20APE6.pdf) | [Código](APE%20006/APE6_CODIGO/) · [README](APE%20006/APE6_CODIGO/README.md) |
| APE 007 | Aguja de Buffon y Monte Carlo | [PDF](APE%20007/INFORME%20APE7.pdf) | [Código](APE%20007/APE7_CODIGO/) · [README](APE%20007/APE7_CODIGO/README.md) |
| APE 008 | Transformada inversa | [PDF](APE%20008/INFORME%20APE8.pdf) | [Código](APE%20008/APE8_CODIGO/) · [README](APE%20008/APE8_CODIGO/README.md) |
| APE 009 | Método de aceptación-rechazo | [PDF](APE%20009/INFORME%20APE9.pdf) | [Código](APE%20009/APE9_CODIGO/) · [README](APE%20009/APE9_CODIGO/README.md) |
| APE 010 | Simulación de distribuciones | [PDF](APE%20010/INFORME%20APE10.pdf) | [Código](APE%20010/APE10_CODIGO/) · [README](APE%20010/APE10_CODIGO/README.md) |

## Cómo descargar y ejecutar

Clonar el repositorio con Git:

```bash 
git clone https://github.com/odalis-rg/Simulacion.git
cd Portafolio_U2
```

Reemplazar la URL por la del repositorio personal. Si se descarga como ZIP, descomprimirlo y abrir una terminal dentro de la carpeta principal.

Abrir el README de cada práctica antes de ejecutarla. Allí se encuentran los requisitos, comandos y explicación de sus resultados. Las rutas contienen espacios, por lo que se recomienda usar comillas al acceder desde la terminal.

## Demostración de ejecución: APE 010

Esta práctica genera muestras de nueve distribuciones, calcula estadísticas y muestra histogramas comparados con las distribuciones teóricas. Se utiliza Python, NumPy, SciPy y Matplotlib.

Desde la raíz del repositorio en Linux:

```bash
cd "APE 010/APE10_CODIGO"
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python Main.py
```

En Windows PowerShell:

```powershell
cd "APE 010/APE10_CODIGO"
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe Main.py
```

### Qué comprobar

- Se muestran estadísticas en la consola y tasas de aceptación teóricas y experimentales.
- Se presentan gráficas de las distribuciones uniforme, beta, Erlang, triangular, exponencial, gamma, Poisson, Johnson y normal.
- El escenario usa 10 000 muestras y semilla 42. Los parámetros están definidos en `Model/Escenario/escenario.py`.
- Para cerrar la ejecución, cerrar las ventanas de gráficas.

Si Linux no dispone de interfaz gráfica, ejecutar desde un escritorio con soporte gráfico para visualizar las ventanas.

## Recomendaciones de ejecución

- Python 3 y pip para los proyectos Python.
- JDK y Maven para las implementaciones Java que lo requieran.
- Instalar las dependencias indicadas en el `requirements.txt` de cada proyecto.
- Las instrucciones específicas de cada APE tienen prioridad sobre esta guía general.
- Los archivos temporales, entornos virtuales y compilaciones se excluyen mediante `.gitignore`; los informes y resultados académicos existentes se conservan.

