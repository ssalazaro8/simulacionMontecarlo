import numpy as np
import pandas as pd
from simulation.motor_montecarlo import ResultadoSimulacion
from config.parametros import PENSION_MINIMA


def construir_tabla_resumen(resultados: list) -> pd.DataFrame:
    
    filas = []
    for r in resultados:
        filas.append({
            "Escenario"             : r.nombre,
            "N simulaciones"        : f"{r.n_sim:,}",
            "Capital promedio (M$)" : f"{r.media / 1e6:,.1f}",
            "Capital mediana (M$)"  : f"{r.mediana / 1e6:,.1f}",
            "Desv. estándar (M$)"   : f"{r.desviacion / 1e6:,.1f}",
            "IC 95% inferior (M$)"  : f"{r.ic_inferior / 1e6:,.1f}",
            "IC 95% superior (M$)"  : f"{r.ic_superior / 1e6:,.1f}",
            "VaR 5% (M$)"           : f"{r.percentil_5 / 1e6:,.1f}",
            "Pensión media ($/mes)" : f"{r.pension_media:,.0f}",
            "Prob. éxito (%)"       : f"{r.probabilidad_exito(PENSION_MINIMA):.1f}%",
        })
    return pd.DataFrame(filas)


def calcular_convergencia(resultado: ResultadoSimulacion) -> dict:

    capitales   = resultado.capitales
    paso        = 500
    iteraciones = list(range(paso, len(capitales) + 1, paso))
    medias_acumuladas = [
        np.mean(capitales[:i]) / 1e6
        for i in iteraciones
    ]
    return {
        "iteraciones"      : iteraciones,
        "medias_acumuladas": medias_acumuladas,
    }


def analisis_sensibilidad(
    clase_fondo,
    rango_rentabilidad: np.ndarray,
    rango_salario: np.ndarray,
    parametros_base: dict,
    n_sim: int = 2_000,
) -> dict:
    
    np.random.seed(42)

    medias_rent = []
    for r in rango_rentabilidad:
        fondo = clase_fondo(
            meses           = parametros_base["meses"],
            salario_inicial = parametros_base["salario_inicial"],
            media_rent      = r,
            sigma_rent      = parametros_base["sigma_rent"],
            media_sal       = parametros_base["media_sal"],
            sigma_sal       = parametros_base["sigma_sal"],
        )
        caps = [fondo.simular_una_trayectoria() for _ in range(n_sim)]
        medias_rent.append(np.mean(caps) / 1e6)

    medias_sal = []
    for s in rango_salario:
        fondo = clase_fondo(
            meses           = parametros_base["meses"],
            salario_inicial = parametros_base["salario_inicial"],
            media_rent      = parametros_base["media_rent"],
            sigma_rent      = parametros_base["sigma_rent"],
            media_sal       = s,
            sigma_sal       = parametros_base["sigma_sal"],
        )
        caps = [fondo.simular_una_trayectoria() for _ in range(n_sim)]
        medias_sal.append(np.mean(caps) / 1e6)

    return {
        "rent"   : {"valores": rango_rentabilidad, "medias_capital": medias_rent},
        "salario": {"valores": rango_salario,       "medias_capital": medias_sal},
    }