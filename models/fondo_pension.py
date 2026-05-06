import numpy as np
from config.parametros import PCT_COTIZACION, MESES_VIDA_POST_RETIRO


class FondoPension:
   
    def __init__(
        self,
        meses: int,
        salario_inicial: float,
        media_rent: float,
        sigma_rent: float,
        media_sal: float,
        sigma_sal: float,
    ):
        self.meses           = meses
        self.salario_inicial = salario_inicial
        self.media_rent      = media_rent
        self.sigma_rent      = sigma_rent
        self.media_sal       = media_sal
        self.sigma_sal       = sigma_sal

    def simular_una_trayectoria(self) -> float:
   
        fondo   = 0.0
        salario = self.salario_inicial
        anios   = self.meses // 12 + 1

        # Generamos todos los shocks aleatorios de una vez (más eficiente)
        rentabilidades_anuales  = np.random.normal(self.media_rent, self.sigma_rent, anios)
        crecimientos_salariales = np.random.normal(self.media_sal,  self.sigma_sal,  anios)

        # Restricciones realistas:
        # - Rentabilidad mínima -30% (no quiebra total del fondo)
        # - Salario nominal no baja (legislación colombiana)
        rentabilidades_anuales  = np.clip(rentabilidades_anuales,  -0.30, None)
        crecimientos_salariales = np.clip(crecimientos_salariales,  0.00, None)

        for mes in range(1, self.meses + 1):
            indice_anio = (mes - 1) // 12

            # Rentabilidad anual convertida a mensual (capitalización compuesta)
            r_mensual = (1 + rentabilidades_anuales[indice_anio]) ** (1 / 12) - 1

            # Aporte mensual al fondo individual
            cotizacion  = salario * PCT_COTIZACION

            # Rendimiento generado sobre el saldo acumulado
            rendimiento = fondo * r_mensual

            # Actualización del fondo
            fondo += cotizacion + rendimiento

            # Ajuste salarial al inicio de cada nuevo año
            if mes % 12 == 0:
                salario *= (1 + crecimientos_salariales[indice_anio])

        return fondo

    def calcular_pension_mensual(self, capital: float) -> float:
  
        return capital / MESES_VIDA_POST_RETIRO