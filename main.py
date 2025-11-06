from empleados.empleados import Empleado
from empleados.empleado_tiempo_completo import EmpleadoTiempoCompleto
from empleados.empleado_por_horas import EmpleadoPorHoras


def main() -> None:
    empleado_tc = EmpleadoTiempoCompleto(
        nombre="Ana",
        apellido="Pérez",
        id_empleado="TC-001",
        salario_base=1000.0,
    )

    empleado_horas = EmpleadoPorHoras(
        nombre="Luis",
        apellido="García",
        id_empleado="H-001",
        salario_base=0.0,
        horas_trabajadas=80,
        pago_por_hora=5.5,
    )

    # Lista polimórfica de Empleados
    empleados: list[Empleado] = [empleado_tc, empleado_horas]

    print("Información de empleados:\n")
    for empleado in empleados:
        empleado.mostrar_informacion()


if __name__ == "__main__":
    main()
