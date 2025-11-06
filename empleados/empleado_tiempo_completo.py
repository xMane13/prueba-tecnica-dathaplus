from .empleados import Empleado


class EmpleadoTiempoCompleto(Empleado): #Empleado de tiempo completo, Salario = salario_base + 10% de bono.

    def calcular_salario(self) -> float:
        bono = self.salario_base * 0.10
        return self.salario_base + bono
