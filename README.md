# Prueba técnica Datha+ – Gestión de Empleados

Este proyecto implementa una pequeña aplicación orientada a objetos para la gestión básica de empleados de una empresa. Se modelan dos tipos de empleados a partir de una clase base común, aplicando herencia, encapsulamiento y polimorfismo. El código está organizado de forma modular y versionado con Git mediante commits descriptivos.

## Tecnologías utilizadas

- Lenguaje: Python 3.x
- Estilo: Programación Orientada a Objetos (POO)
- Dependencias externas: no requiere

## Estructura del proyecto

```
.
├─ empleados/
│  ├─ __init__.py
│  ├─ empleados.py
│  ├─ empleado_tiempo_completo.py
│  └─ empleado_por_horas.py
├─ main.py
└─ README.md
```

- `empleados.py`: Define la clase base abstracta `Empleado` con atributos comunes, encapsulamiento y la interfaz `calcular_salario`.
- `empleado_tiempo_completo.py`: Implementa `EmpleadoTiempoCompleto`, cuyo salario es el salario base más un bono del 10 %.
- `empleado_por_horas.py`: Implementa `EmpleadoPorHoras`, cuyo salario se calcula como horas trabajadas por pago por hora.
- `main.py`: Punto de entrada. Crea instancias de ambos tipos de empleados y demuestra polimorfismo utilizando una lista de `Empleado`.

## Conceptos de diseño aplicados

1. **Herencia**  
   Las clases `EmpleadoTiempoCompleto` y `EmpleadoPorHoras` extienden la clase base `Empleado`, reutilizando atributos y comportamiento común.

2. **Polimorfismo**  
   En `main.py` se utiliza una colección de tipo `Empleado` para invocar `mostrar_informacion()` y `calcular_salario()` sin conocer el tipo concreto de cada objeto. Cada subclase provee su propia implementación de `calcular_salario`.

3. **Encapsulamiento**  
   Los atributos se definen como protegidos (`_atributo`) y se exponen mediante propiedades (`@property` y setters) para controlar su acceso y validación.

4. **Clases abstractas**  
   La clase `Empleado` hereda de `ABC` y define `calcular_salario` como método abstracto, garantizando que cada subclase implemente su propia lógica de cálculo.

## Cómo ejecutar el proyecto

1. Clonar el repositorio:
   ```
   git clone https://github.com/xMane13/prueba-tecnica-dathaplus.git
   cd prueba-tecnica-dathaplus
   ```

2. Ejecutar el programa principal:
   ```
   python main.py
   ```

Esto mostrará en consola la información de cada empleado y su salario calculado.

## Uso de Git

El desarrollo se registró mediante commits pequeños y descriptivos, siguiendo estos pasos lógicos:

- Inicialización del proyecto y estructura básica.
- Creación de la clase base `Empleado`.
- Implementación de `EmpleadoTiempoCompleto`.
- Implementación de `EmpleadoPorHoras`.
- Creación de `main.py` y demostración de polimorfismo.
- Refactorización menor y documentación.

Este historial permite seguir claramente la evolución del proyecto y la forma de abordar el problema.
