# 📊 Simulación Monte Carlo del Sistema Pensional Colombiano

## 🧠 Descripción del Proyecto

Este proyecto implementa una **Simulación Monte Carlo** para analizar el comportamiento del ahorro pensional en Colombia bajo condiciones de incertidumbre.

El modelo simula la evolución del capital acumulado de un individuo considerando variables aleatorias como:

* Crecimiento salarial
* Rentabilidad de los fondos de pensiones

Dado que estos factores no son determinísticos, se utiliza Monte Carlo para generar múltiples escenarios posibles y así evaluar el riesgo y la variabilidad de los resultados.

Este enfoque es clave en finanzas de largo plazo, donde el **interés compuesto** amplifica tanto ganancias como pérdidas.

---

## 🛠️ Tecnologías Utilizadas

| Herramienta | Uso principal                    |
| ----------- | -------------------------------- |
| Python 3.11.4  | Lenguaje principal de desarrollo |
| Pandas      | Manipulación de datos            |
| NumPy       | Cálculo numérico y simulación    |
| Matplotlib  | Visualización de resultados      |
| Seaborn     | Gráficos estadísticos            |

---

## ⚙️ Instalación

Configura el entorno de trabajo con los siguientes pasos:

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno
# Linux / Mac
source venv/bin/activate

# Windows
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

---

## 📁 Estructura del Proyecto

```
📦 
simulacionMontecarlo/
├── .gitignore
├── requirements.txt
├── main.py
├── config/
│   ├── __init__.py
│   └── parametros.py
├── models/
│   ├── __init__.py
│   └── fondo_pension.py
├── simulation/
│   ├── __init__.py
│   └── motor_montecarlo.py
├── analysis/
│   ├── __init__.py
│   └── estadisticas.py
├── visualization/
│   ├── __init__.py
│   └── graficos.py
├── utils/
│   ├── __init__.py
│   └── reporte.py
└── resultados/
```

---

## ▶️ Uso del Simulador

### 1. Activar el entorno virtual

```bash
# Linux / Mac
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 2. Ejecutar la simulación

```bash
python scripts/simulacion.py
```

---

## ⚙️ Configuración de parámetros

Dentro del archivo `scripts/simulacion.py` puedes modificar:

* `n_iteraciones` → Número de simulaciones (recomendado: 10,000)
* `salario_inicial` → Salario base
* `tasa_crecimiento_salarial` → Media y volatilidad
* `tasa_rentabilidad` → Media y desviación estándar
* `periodo_cotizacion` → Años de aporte
* `escenario` → A, B o C

---

## 📤 Salida del programa

Al ejecutar el script, obtendrás:

### 📊 En consola:

* Capital promedio final
* Percentiles (riesgo: 5% y 95%)

### 📁 En la carpeta `outputs/`:

* Histogramas de resultados
* Gráficos comparativos por escenario

---

## 🧪 Ejemplo de ejecución

```
Simulación iniciada...
Iteraciones: 10000

Resultados:
Capital promedio final: $350,000,000
Percentil 5: $180,000,000
Percentil 95: $620,000,000

Gráficos guardados en /outputs
```

---

## 🔬 Metodología

El modelo utiliza simulación Monte Carlo bajo los siguientes supuestos:

* Las **rentabilidades** siguen una distribución aleatoria (normal).
* El **salario** evoluciona como un proceso estocástico.
* Se aplica **interés compuesto** sobre los aportes acumulados.

Se ejecutan **10,000 iteraciones** para garantizar la **convergencia estadística**, asegurando que los resultados sean estables y representativos.

Cada simulación representa una posible trayectoria financiera del individuo.

---

## 📈 Resultados Clave

* El **Escenario C (tiempo de cotización)** es el factor con mayor impacto en el capital final.
* El **interés compuesto** domina el comportamiento a largo plazo.
* Existe alta variabilidad en los resultados, lo que evidencia el riesgo del sistema.
* Pequeñas diferencias en rentabilidad generan grandes cambios en el resultado final.

---

## 📊 Visualizaciones

El proyecto genera:

* Histogramas de distribución del capital final
* Comparaciones entre escenarios
* Análisis de dispersión

---

**Profesor:**

* Juan Carlos Rivera

**Universidad:**

* Universidad EAFIT

---

## 📌 Notas Finales

Este proyecto demuestra cómo herramientas cuantitativas permiten modelar problemas reales bajo incertidumbre.

La Simulación Monte Carlo no busca un único resultado, sino analizar la **distribución de posibles escenarios**, lo cual es fundamental para la toma de decisiones financieras informadas.

---
