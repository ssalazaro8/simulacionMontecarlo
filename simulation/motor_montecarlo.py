import numpy as np
from models.fondo_pension import FondoPension
from config.parametros import N_SIMULACIONES, SEMILLA_ALEATORIA


class ResultadoSimulacion:
   
    def __init__(self, nombre: str, capitales: np.ndarray, pensiones: np.ndarray, n_sim: int):
        self.nombre    = nombre
        self.capitales = capitales
        self.pensiones = pensiones
        self.n_sim     = n_sim

    # ── Métricas sobre el capital acumulado ───────────────────────────────────

    @property
    def media(self) -> float:
        return float(np.mean(self.capitales))

    @property
    def mediana(self) -> float:
        return float(np.median(self.capitales))

    @property
    def desviacion(self) -> float:
        return float(np.std(self.capitales))

    @property
    def percentil_5(self) -> float:
        """VaR al 5%: capital por debajo del cual cae el 5% peor de los casos."""
        return float(np.percentile(self.capitales, 5))

    @property
    def percentil_95(self) -> float:
        return float(np.percentile(self.capitales, 95))

    @property
    def ic_inferior(self) -> float:
        """Límite inferior del intervalo de confianza al 95%."""
        return float(np.percentile(self.capitales, 2.5))

    @property
    def ic_superior(self) -> float:
        """Límite superior del intervalo de confianza al 95%."""
        return float(np.percentile(self.capitales, 97.5))

    # ── Métricas sobre la pensión mensual ─────────────────────────────────────

    @property
    def pension_media(self) -> float:
        return float(np.mean(self.pensiones))

    def probabilidad_exito(self, pension_minima: float) -> float:
     
        return float(np.mean(self.pensiones >= pension_minima) * 100)


class MotorMonteCarlo:


    def __init__(self, parametros: dict, n_simulaciones: int = N_SIMULACIONES):
        self.parametros     = parametros
        self.n_simulaciones = n_simulaciones

    def ejecutar(self) -> ResultadoSimulacion:
     
        np.random.seed(SEMILLA_ALEATORIA)

        fondo = FondoPension(
            meses           = self.parametros["meses"],
            salario_inicial = self.parametros["salario_inicial"],
            media_rent      = self.parametros["media_rent"],
            sigma_rent      = self.parametros["sigma_rent"],
            media_sal       = self.parametros["media_sal"],
            sigma_sal       = self.parametros["sigma_sal"],
        )

        capitales = np.array([
            fondo.simular_una_trayectoria()
            for _ in range(self.n_simulaciones)
        ])

        pensiones = np.array([
            fondo.calcular_pension_mensual(cap)
            for cap in capitales
        ])

        return ResultadoSimulacion(
            nombre    = self.parametros["nombre"],
            capitales = capitales,
            pensiones = pensiones,
            n_sim     = self.n_simulaciones,
        )