from simulation.motor_montecarlo import ResultadoSimulacion
from config.parametros import PENSION_MINIMA


def imprimir_encabezado() -> None:
    linea = "=" * 62
    print(linea)
    print("  SIMULACIÓN MONTE CARLO")
    print("  Régimen Privado de Pensiones — RAIS Colombia")
    print("  Universidad EAFIT | Métodos Cuantitativos 2026")
    print(linea)


def imprimir_resultado(resultado: ResultadoSimulacion) -> None:
    """Imprime resumen estadístico de un escenario en consola."""
    separador = "─" * 58
    prob      = resultado.probabilidad_exito(PENSION_MINIMA)

    print(f"\n  {separador}")
    print(f"  {resultado.nombre}")
    print(f"  {separador}")
    print(f"  Iteraciones            : {resultado.n_sim:,}")
    print(f"  Capital promedio       : ${resultado.media/1e6:,.1f}M")
    print(f"  Capital mediana        : ${resultado.mediana/1e6:,.1f}M")
    print(f"  Desviación estándar    : ${resultado.desviacion/1e6:,.1f}M")
    print(f"  IC 95%                 : [${resultado.ic_inferior/1e6:,.1f}M  —  ${resultado.ic_superior/1e6:,.1f}M]")
    print(f"  VaR al 5% (peor caso)  : ${resultado.percentil_5/1e6:,.1f}M")
    print(f"  Pensión media mensual  : ${resultado.pension_media:,.0f}")
    print(f"  Prob. pensión ≥ mínima : {prob:.1f}%")


def imprimir_conclusion_sensibilidad(datos: dict) -> None:
    """Imprime la conclusión del análisis de sensibilidad."""
    rent_caps = datos["rent"]["medias_capital"]
    sal_caps  = datos["salario"]["medias_capital"]

    impacto_rent = (max(rent_caps) - min(rent_caps)) / min(rent_caps) * 100
    impacto_sal  = (max(sal_caps)  - min(sal_caps))  / min(sal_caps)  * 100

    print("\n" + "=" * 62)
    print("  CONCLUSIÓN — ANÁLISIS DE SENSIBILIDAD")
    print("=" * 62)
    print(f"  Variando RENTABILIDAD del fondo (5% → 17%):")
    print(f"    Capital promedio cambia un {impacto_rent:.0f}%")
    print(f"  Variando CRECIMIENTO SALARIAL (1% → 11%):")
    print(f"    Capital promedio cambia un {impacto_sal:.0f}%")
    print()
    print("  ► La RENTABILIDAD es la variable dominante del modelo.")
    print("    El efecto compuesto del interés supera ampliamente")
    print("    el impacto del crecimiento salarial a largo plazo.")
    print("=" * 62)