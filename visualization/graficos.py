import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from simulation.motor_montecarlo import ResultadoSimulacion
from config.parametros import PENSION_MINIMA, MEDIA_CRECIMIENTO_SALARIO, RENTABILIDAD_RIESGO_MEDIO

# Estilo global de las gráficas
plt.rcParams.update({
    "font.family"       : "DejaVu Sans",
    "axes.spines.top"   : False,
    "axes.spines.right" : False,
    "axes.facecolor"    : "#FAFAFA",
    "figure.facecolor"  : "#F5F5F5",
})

CARPETA_SALIDA = "resultados/"


def grafico_histogramas_comparativos(
    resultados  : list,
    colores     : list,
    ruta_salida : str = CARPETA_SALIDA + "01_histogramas_capital.png",
) -> None:
   
    fig, ejes = plt.subplots(1, 3, figsize=(17, 5.5))
    fig.suptitle(
        "Distribución del Capital Acumulado por Escenario\n"
        "Simulación Monte Carlo — RAIS Colombia — EAFIT 2026",
        fontsize=13, fontweight="bold", y=1.01,
    )

    for ax, r, color in zip(ejes, resultados, colores):
        caps_M = r.capitales / 1e6

        ax.hist(caps_M, bins=70, color=color, alpha=0.70,
                edgecolor="white", linewidth=0.4, density=True)

        ax.axvline(r.media / 1e6, color="navy", lw=2, linestyle="--",
                   label=f"Media: ${r.media/1e6:.0f}M")
        ax.axvline(r.percentil_5 / 1e6, color="darkorange", lw=2, linestyle=":",
                   label=f"VaR 5%: ${r.percentil_5/1e6:.0f}M")
        ax.axvline(r.ic_inferior / 1e6, color="gray", lw=1.2, linestyle="-.", alpha=0.6)
        ax.axvline(r.ic_superior / 1e6, color="gray", lw=1.2, linestyle="-.", alpha=0.6,
                   label="IC 95%")

        ax.set_title(r.nombre, fontsize=10, fontweight="bold", pad=8)
        ax.set_xlabel("Capital final (millones COP)", fontsize=9)
        ax.set_ylabel("Densidad", fontsize=9)
        ax.legend(fontsize=8)
        ax.tick_params(labelsize=8)

    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  -> Guardado: {ruta_salida}")


def grafico_pensiones_comparativo(
    resultados  : list,
    colores     : list,
    ruta_salida : str = CARPETA_SALIDA + "02_pensiones_comparativo.png",
) -> None:
    """
    Histogramas de pensión mensual con línea de pensión mínima
    y probabilidad de éxito sombreada en verde.
    """
    fig, ejes = plt.subplots(1, 3, figsize=(17, 5.5))
    fig.suptitle(
        "Distribución de la Pensión Mensual Estimada por Escenario\n"
        "(Línea roja = Pensión mínima garantizada = 1 SMMLV)",
        fontsize=13, fontweight="bold", y=1.01,
    )

    for ax, r, color in zip(ejes, resultados, colores):
        pens_M        = r.pensiones / 1e6
        pension_min_M = PENSION_MINIMA / 1e6

        ax.hist(pens_M, bins=70, color=color, alpha=0.70,
                edgecolor="white", linewidth=0.4, density=True)

        ax.axvline(r.pension_media / 1e6, color="navy", lw=2, linestyle="--",
                   label=f"Media: ${r.pension_media:,.0f}")
        ax.axvline(pension_min_M, color="red", lw=2.5, linestyle="-",
                   label="Pensión mínima (1 SMMLV)")

        # Área de éxito: pensión >= mínimo
        prob = r.probabilidad_exito(PENSION_MINIMA)
        kde  = stats.gaussian_kde(pens_M)
        x_ok = np.linspace(pension_min_M, pens_M.max(), 200)
        ax.fill_between(x_ok, kde(x_ok), alpha=0.20, color="green",
                        label=f"P(éxito) = {prob:.1f}%")

        ax.set_title(r.nombre, fontsize=10, fontweight="bold", pad=8)
        ax.set_xlabel("Pensión mensual (millones COP)", fontsize=9)
        ax.set_ylabel("Densidad", fontsize=9)
        ax.legend(fontsize=8)
        ax.tick_params(labelsize=8)

    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  -> Guardado: {ruta_salida}")


def grafico_boxplot_comparativo(
    resultados  : list,
    colores     : list,
    ruta_salida : str = CARPETA_SALIDA + "03_boxplot_comparativo.png",
) -> None:
    """
    Boxplot comparativo de capital y pensión para los 3 escenarios.
    Las muescas representan el IC 95% sobre la mediana.
    """
    fig, (ax_capital, ax_pension) = plt.subplots(1, 2, figsize=(13, 6))
    fig.suptitle(
        "Comparativo entre Escenarios — Capital y Pensión\n"
        "(Muescas = Intervalo de confianza 95% sobre la mediana)",
        fontsize=13, fontweight="bold",
    )

    etiquetas = [r.nombre.split("—")[0].strip() for r in resultados]

    # Panel izquierdo: capital acumulado
    datos_capital = [r.capitales / 1e6 for r in resultados]
    bp1 = ax_capital.boxplot(datos_capital, patch_artist=True, notch=True,
                              medianprops=dict(color="white", linewidth=2.5))
    for patch, color in zip(bp1["boxes"], colores):
        patch.set_facecolor(color)
        patch.set_alpha(0.75)
    ax_capital.set_xticks([1, 2, 3])
    ax_capital.set_xticklabels(etiquetas, fontsize=9)
    ax_capital.set_ylabel("Capital acumulado (millones COP)", fontsize=9)
    ax_capital.set_title("Capital Final", fontsize=11, fontweight="bold")

    # Panel derecho: pensión mensual
    datos_pension = [r.pensiones / 1e6 for r in resultados]
    bp2 = ax_pension.boxplot(datos_pension, patch_artist=True, notch=True,
                              medianprops=dict(color="white", linewidth=2.5))
    for patch, color in zip(bp2["boxes"], colores):
        patch.set_facecolor(color)
        patch.set_alpha(0.75)
    ax_pension.axhline(PENSION_MINIMA / 1e6, color="red", lw=2, linestyle="--",
                       label="Pensión mínima")
    ax_pension.set_xticks([1, 2, 3])
    ax_pension.set_xticklabels(etiquetas, fontsize=9)
    ax_pension.set_ylabel("Pensión mensual (millones COP)", fontsize=9)
    ax_pension.set_title("Pensión Mensual Estimada", fontsize=11, fontweight="bold")
    ax_pension.legend(fontsize=9)

    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  -> Guardado: {ruta_salida}")


def grafico_convergencia(
    datos_convergencia : dict,
    nombre_escenario   : str,
    ruta_salida        : str = CARPETA_SALIDA + "04_convergencia.png",
) -> None:
    """
    Media acumulada del capital vs número de iteraciones.
    Demuestra que 10,000 iteraciones son suficientes para estabilizar el resultado.
    """
    fig, ax = plt.subplots(figsize=(10, 5))

    iters  = datos_convergencia["iteraciones"]
    medias = datos_convergencia["medias_acumuladas"]

    ax.plot(iters, medias, color="#1565C0", lw=2.5, label="Media acumulada")
    ax.axhline(medias[-1], color="gray", lw=1.5, linestyle="--",
               label=f"Valor final: ${medias[-1]:.1f}M")

    # Banda ±1% alrededor del valor final para visualizar la estabilización
    banda = medias[-1] * 0.01
    ax.fill_between(iters, medias[-1] - banda, medias[-1] + banda,
                    alpha=0.15, color="green", label="Banda ±1% (zona estable)")

    ax.set_title(
        f"Análisis de Convergencia — {nombre_escenario}\n"
        "La media se estabiliza confirmando que 10,000 iteraciones son suficientes",
        fontsize=11, fontweight="bold",
    )
    ax.set_xlabel("Número de iteraciones", fontsize=10)
    ax.set_ylabel("Capital promedio acumulado (millones COP)", fontsize=10)
    ax.legend(fontsize=9)
    ax.tick_params(labelsize=9)

    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  -> Guardado: {ruta_salida}")


def grafico_sensibilidad(
    datos_sensibilidad : dict,
    ruta_salida        : str = CARPETA_SALIDA + "05_sensibilidad.png",
) -> None:
    """
    Impacto de variar la rentabilidad vs el crecimiento salarial.
    Identifica cuál es la variable más crítica del modelo.
    """
    fig, (ax_r, ax_s) = plt.subplots(1, 2, figsize=(13, 5.5))

    rent_vals = datos_sensibilidad["rent"]["valores"] * 100
    rent_caps = datos_sensibilidad["rent"]["medias_capital"]
    sal_vals  = datos_sensibilidad["salario"]["valores"] * 100
    sal_caps  = datos_sensibilidad["salario"]["medias_capital"]

    # Panel izquierdo: sensibilidad a la rentabilidad
    ax_r.plot(rent_vals, rent_caps, "o-", color="#1565C0", lw=2.5, markersize=6)
    ax_r.axvline(RENTABILIDAD_RIESGO_MEDIO * 100, color="gray", lw=1.5,
                 linestyle="--", label=f"Base: {RENTABILIDAD_RIESGO_MEDIO*100:.1f}%")
    ax_r.fill_between(rent_vals, rent_caps, alpha=0.10, color="#1565C0")
    ax_r.set_title("Sensibilidad a la Rentabilidad del Fondo",
                   fontsize=11, fontweight="bold")
    ax_r.set_xlabel("Rentabilidad anual del fondo (%)", fontsize=10)
    ax_r.set_ylabel("Capital promedio (millones COP)", fontsize=10)
    ax_r.legend(fontsize=9)
    ax_r.tick_params(labelsize=9)

    # Panel derecho: sensibilidad al crecimiento salarial
    ax_s.plot(sal_vals, sal_caps, "s-", color="#2E7D32", lw=2.5, markersize=6)
    ax_s.axvline(MEDIA_CRECIMIENTO_SALARIO * 100, color="gray", lw=1.5,
                 linestyle="--", label=f"Base: {MEDIA_CRECIMIENTO_SALARIO*100:.1f}%")
    ax_s.fill_between(sal_vals, sal_caps, alpha=0.10, color="#2E7D32")
    ax_s.set_title("Sensibilidad al Crecimiento Salarial",
                   fontsize=11, fontweight="bold")
    ax_s.set_xlabel("Crecimiento salarial anual (%)", fontsize=10)
    ax_s.set_ylabel("Capital promedio (millones COP)", fontsize=10)
    ax_s.legend(fontsize=9)
    ax_s.tick_params(labelsize=9)

    impacto_rent = (max(rent_caps) - min(rent_caps)) / min(rent_caps) * 100
    impacto_sal  = (max(sal_caps)  - min(sal_caps))  / min(sal_caps)  * 100

    fig.suptitle(
        f"Análisis de Sensibilidad — Impacto relativo:\n"
        f"Rentabilidad: {impacto_rent:.0f}%  |  Crecimiento salarial: {impacto_sal:.0f}%",
        fontsize=12, fontweight="bold",
    )

    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  -> Guardado: {ruta_salida}")