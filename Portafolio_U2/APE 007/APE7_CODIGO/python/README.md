# Aguja de Buffon — Python

## Requisitos
- Python 3.9 o superior.
- `matplotlib` (solo para las gráficas): `pip install -r requirements.txt`.

## Ejecución
Desde la carpeta `python/`:

```bash
python3 -m src.main
```

El programa ejecuta N = 1 000, 10 000, 100 000 y 1 000 000. Cada experimento reinicia el LCG con la semilla 12345; por tanto, las muestras son anidadas y reproducibles.

Las gráficas (π estimado, error absoluto y tiempo de ejecución) se guardan automáticamente en `python/graficas/`.
