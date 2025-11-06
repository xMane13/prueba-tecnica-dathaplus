from .empleados import Empleado


class EmpleadoPorHoras(Empleado): #Empleado por horas. Salario = horas_trabajadas * pago_por_hora.

    def __init__(
        self,
        nombre: str,
        apellido: str,
        id_empleado: str,
        salario_base: float,
        horas_trabajadas: float,
        pago_por_hora: float,
    ):
        super().__init__(nombre, apellido, id_empleado, salario_base)
        self._horas_trabajadas = horas_trabajadas
        self._pago_por_hora = pago_por_hora

    @property
    def horas_trabajadas(self) -> float:
        return self._horas_trabajadas

    @horas_trabajadas.setter
    def horas_trabajadas(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("Las horas trabajadas no pueden ser negativas")
        self._horas_trabajadas = valor

    @property
    def pago_por_hora(self) -> float:
        return self._pago_por_hora

    @pago_por_hora.setter
    def pago_por_hora(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("El pago por hora no puede ser negativo")
        self._pago_por_hora = valor

    def calcular_salario(self) -> float:
        return self.horas_trabajadas * self.pago_por_hora
