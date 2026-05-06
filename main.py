import os
import sys
import numpy as np

# Añadimos la raíz del proyecto al path para que los imports funcionen
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.parametros           import ESCENARIOS, N_SIMULACIONES
from models.fondo_pension         import FondoPension
from simulation.motor_montecarlo  import MotorMonteCarlo
from analysis.estadisticas        import (
    construir_tabla_resumen,
    calcular_convergencia,
    analisis_sensibilidad,
)
from visualization.graficos       import (
    grafico_histogramas_comparativos,
    grafico_pensiones_comparativo,
    grafico_boxplot_comparativo,
    grafico_convergencia,
    grafico_sensibilidad,
)
from utils.reporte                import (
    imprimir_encabezado,
    imprimir_resultado,
    imprimir_conclusion_sensibilidad,
)


def main():

    # 0. Preparación 
    os.makedirs("resultados", exist_ok=True)
    imprimir_encabezado()

    #  1. Ejecutar los 3 escenarios Monte Carlo 
    print(f"\n  Ejecutando {N_SIMULACIONES:,} iteraciones por escenario...\n")

    resultados = []
    colores    = []

    for clave in ["A", "B", "C"]:
        params = ESCENARIOS[clave]
        print(f"  [{clave}] {params['descripcion']}")

        motor     = MotorMonteCarlo(params, n_simulaciones=N_SIMULACIONES)
        resultado = motor.ejecutar()

        resultados.append(resultado)
        colores.append(params["color"])

    #  2. Imprimir resultados en consola 
    print("\n" + "=" * 62)
    print("  RESULTADOS DE LA SIMULACIÓN")
    print("=" * 62)

    for r in resultados:
        imprimir_resultado(r)

    #  3. Generar gráficos 
    print("\n" + "=" * 62)
    print("  GENERANDO GRÁFICOS...")
    print("=" * 62)

    grafico_histogramas_comparativos(resultados, colores)
    grafico_pensiones_comparativo(resultados, colores)
    grafico_boxplot_comparativo(resultados, colores)

    #  4. Convergencia (escenario base A) 
    datos_convergencia = calcular_convergencia(resultados[0])
    grafico_convergencia(datos_convergencia, resultados[0].nombre)

    #  5. Análisis de sensibilidad 
    print("\n  Ejecutando análisis de sensibilidad (puede tardar ~30 seg)...")

    datos_sens = analisis_sensibilidad(
        clase_fondo        = FondoPension,
        rango_rentabilidad = np.arange(0.05, 0.18, 0.01),
        rango_salario      = np.arange(0.01, 0.12, 0.01),
        parametros_base    = ESCENARIOS["A"],
        n_sim              = 2_000,
    )
    grafico_sensibilidad(datos_sens)
    imprimir_conclusion_sensibilidad(datos_sens)

    #  6. Exportar tabla resumen 
    tabla    = construir_tabla_resumen(resultados)
    ruta_csv = "resultados/resumen_escenarios.csv"
    tabla.to_csv(ruta_csv, index=False, encoding="utf-8-sig")
    print(f"\n  -> Guardado: {ruta_csv}")
    print("\n  Tabla resumen:")
    print(tabla.to_string(index=False))

    print("\n" + "=" * 62)
    print("  Simulación completada. Revisa la carpeta /resultados/")
    print("=" * 62)


if __name__ == "__main__":
    main()