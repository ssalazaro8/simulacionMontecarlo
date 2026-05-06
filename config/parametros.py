# ── Datos salariales base (del Excel del profesor) ────────────────────────────
SALARIO_MINIMO_INICIAL  = 2_000_000   # COP — SMMLV 2026
SALARIO_BASE_INICIAL    = 4_000_000   # COP — salario inicial del cotizante (2× SMMLV)

# ── Cotización al RAIS (Régimen de Ahorro Individual con Solidaridad) ─────────
# El 16% del salario va a pensión; el trabajador paga 4% y el empleador 12%.
# De ese 16%, aproximadamente 10.51% va al fondo individual y el resto a
# solidaridad, garantía de pensión mínima y comisiones de administración.
PCT_COTIZACION = 0.1051   # porcentaje que efectivamente entra al fondo individual

# ── Rentabilidades esperadas por tipo de fondo (anuales, nominales) ───────────
# Fuente: Superintendencia Financiera de Colombia — historial RAIS
RENTABILIDAD_ALTO_RIESGO  = 0.1150   # Fondo de Mayor Riesgo (renta variable)
RENTABILIDAD_RIESGO_MEDIO = 0.0965   # Fondo Moderado (equilibrado)
RENTABILIDAD_BAJO_RIESGO  = 0.0800   # Fondo Conservador (renta fija)

# Volatilidad (sigma) de la rentabilidad: calibrada con los datos del Excel.
# El profesor usó sigma ≈ 12.4% en sus simulaciones de clase.
SIGMA_RENTABILIDAD = 0.124

# ── Crecimiento salarial ───────────────────────────────────────────────────────
MEDIA_CRECIMIENTO_SALARIO = 0.060   # 6% anual promedio histórico Colombia
SIGMA_CRECIMIENTO_SALARIO = 0.030   # desviación estándar del crecimiento

# ── Parámetros de tiempo ──────────────────────────────────────────────────────
ANIOS_COTIZACION_BASE       = 25   # escenario base: 25 años cotizando
ANIOS_COTIZACION_EXTENDIDO  = 30   # escenario C: 5 años adicionales

# ── Parámetros actuariales para calcular la pensión mensual ──────────────────
# Se asume una esperanza de vida post-retiro de 20 años (tabla de mortalidad RV08).
# La pensión mensual = Capital acumulado / número de meses de vida esperada.
MESES_VIDA_POST_RETIRO = 240   # 20 años × 12 meses

# Pensión mínima garantizada por el sistema = 1 SMMLV
PENSION_MINIMA = SALARIO_MINIMO_INICIAL

# ── Parámetros de simulación Monte Carlo ─────────────────────────────────────
N_SIMULACIONES    = 10_000   # iteraciones por escenario
SEMILLA_ALEATORIA = 42       # semilla para reproducibilidad de resultados

# ── Definición de los 3 escenarios del taller ─────────────────────────────────
ESCENARIOS = {
    "A": {
        "nombre"         : "Escenario A — Base",
        "descripcion"    : "Condiciones normales: 25 años, fondo moderado (9.65%), crecimiento salarial 6%",
        "meses"          : ANIOS_COTIZACION_BASE * 12,
        "salario_inicial": SALARIO_BASE_INICIAL,
        "media_rent"     : RENTABILIDAD_RIESGO_MEDIO,
        "sigma_rent"     : SIGMA_RENTABILIDAD,
        "media_sal"      : MEDIA_CRECIMIENTO_SALARIO,
        "sigma_sal"      : SIGMA_CRECIMIENTO_SALARIO,
        "color"          : "#1565C0",
    },
    "B": {
        "nombre"         : "Escenario B — Estrés de Mercado",
        "descripcion"    : "Crisis financiera: alta volatilidad (sigma×2), rendimiento 8%, crecimiento salarial 3%",
        "meses"          : ANIOS_COTIZACION_BASE * 12,
        "salario_inicial": SALARIO_BASE_INICIAL,
        "media_rent"     : RENTABILIDAD_BAJO_RIESGO,
        "sigma_rent"     : SIGMA_RENTABILIDAD * 2.0,
        "media_sal"      : MEDIA_CRECIMIENTO_SALARIO * 0.50,
        "sigma_sal"      : SIGMA_CRECIMIENTO_SALARIO * 1.50,
        "color"          : "#C62828",
    },
    "C": {
        "nombre"         : "Escenario C — Extensión Laboral",
        "descripcion"    : "Cotizar 5 años adicionales (30 años total), mismas condiciones que A",
        "meses"          : ANIOS_COTIZACION_EXTENDIDO * 12,
        "salario_inicial": SALARIO_BASE_INICIAL,
        "media_rent"     : RENTABILIDAD_RIESGO_MEDIO,
        "sigma_rent"     : SIGMA_RENTABILIDAD,
        "media_sal"      : MEDIA_CRECIMIENTO_SALARIO,
        "sigma_sal"      : SIGMA_CRECIMIENTO_SALARIO,
        "color"          : "#2E7D32",
    },
}