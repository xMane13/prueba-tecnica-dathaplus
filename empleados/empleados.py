from abc import ABC, abstractmethod


class Empleado(ABC):   # Clase base para empleados. Define atributos comunes y la interfaz para calcular salario.

    def __init__(self, nombre: str, apellido: str, id_empleado: str, salario_base: float):
        self._nombre = nombre
        self._apellido = apellido
        self._id_empleado = id_empleado
        self._salario_base = salario_base

    # Encapsulamiento
    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor:
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = valor

    @property
    def apellido(self) -> str:
        return self._apellido

    @apellido.setter
    def apellido(self, valor: str) -> None:
        if not valor:
            raise ValueError("El apellido no puede estar vacío")
        self._apellido = valor

    @property
    def id_empleado(self) -> str:
        return self._id_empleado

    @property
    def salario_base(self) -> float:
        return self._salario_base

    @salario_base.setter
    def salario_base(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("El salario base no puede ser negativo")
        self._salario_base = valor

    @abstractmethod
    def calcular_salario(self) -> float: # Metodo para implementar en las clases hijas
        raise NotImplementedError

    def mostrar_informacion(self) -> None: #Mostrar datos del empleado
        salario = self.calcular_salario()
        print(
            f"ID: {self.id_empleado} | "
            f"Nombre: {self.nombre} {self.apellido} | "
            f"Salario calculado: ${salario:.2f}"
        )
