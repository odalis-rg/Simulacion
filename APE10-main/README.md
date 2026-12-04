# APE10 - Distribuciones
## Generador y Simulador de Variables Aleatorias

Este proyecto se realizó con el objetivo de entender cómo se da la generación, prueba y validación de variables aleatorias sin tener que hacer cálculos a mano ni depender de hojas de cálculo, y que podamos aplicar estos conocimientos en nuestros proyectos de simulación, así también poder obtener sus estadísticas descriptivas y visualizar los resultados tanto en consola como en gráficos comparativos.

La idea detrás de su diseño es mantener el código limpio, modular y fácil de extender: si necesitas agregar una nueva distribución o probar otro método de generación, puedes hacerlo sin tener que reescribir toda la aplicación.

---

## ¿Qué hace este proyecto?

* **Generación de muestras aleatorias:** Permite simular 9 distribuciones de probabilidad: **Beta, Erlang, Exponencial, Gamma, Johnson, Normal, Poisson, Triangular y Uniforme**.
* **Métodos de generación intercambiables:** Incluye el método de la **Transformada Inversa** (`TInverseGenerator`, usado por defecto en `Main.py`) y el método de **Aceptación y Rechazo** (`AcceptanceRejection`).
* **Validación estadística automática:** Calcula y compara estadísticas descriptivas experimentales frente a los valores teóricos de cada distribución.
* **Salida en consola y gráficos:** Presenta los resultados en terminal mediante `ConsoleView` y genera visualizaciones con `GraphicsView`.

---

## Tecnologías y librerías utilizadas

El proyecto está desarrollado en **Python 3** y utiliza las siguientes librerías definidas en `requirements.txt`:

* **NumPy (`>=1.26.0`):** Generación de números aleatorios, control de semilla (`seed`) y cálculos vectorizados.
* **SciPy (`>=1.11.0`):** Funciones estadísticas y de distribuciones de probabilidad.
* **Matplotlib (`>=3.8.0`):** Generación de gráficos comparativos.
* **Pandas (`>=2.1.0`):** Organización y manejo tabular de datos y métricas.

---

## Cómo levantar el proyecto (Instalación y uso)

### Requisitos previos
* Tener **Python 3.10** o superior instalado.
* Contar con **pip** y **Git**.

### Paso 1: Clonar o descomprimir el proyecto
Abre una terminal y entra a la carpeta raíz del proyecto (donde se encuentran `Main.py` y `requirements.txt`):

```bash
git clone [https://github.com/odalis-rg/APE10.git](https://github.com/odalis-rg/APE10.git)
cd APE10-main
