import numpy as np


class AnalizadorEstadistico:
    """Calcula estadísticas experimentales, teóricas y errores porcentuales."""

    @staticmethod
    def analizar(muestra, lambd):
        if lambd <= 0:
            raise ValueError("Lambda debe ser mayor que cero.")

        media_exp = float(np.mean(muestra))
        varianza_exp = float(np.var(muestra, ddof=0))
        media_teo = 1.0 / lambd
        varianza_teo = 1.0 / (lambd ** 2)

        error_media = abs(media_exp - media_teo) / media_teo * 100
        error_varianza = abs(varianza_exp - varianza_teo) / varianza_teo * 100

        return {
            "lambda": float(lambd),
            "media_teorica": media_teo,
            "media_experimental": media_exp,
            "varianza_teorica": varianza_teo,
            "varianza_experimental": varianza_exp,
            "error_media_pct": error_media,
            "error_varianza_pct": error_varianza
        }
