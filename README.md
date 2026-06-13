# Tarea Semana 3: Comparación entre Programación Tradicional y POO en Python

**Estudiante:** Fredy Rodrigo Llanos Verdezoto  
**Institución:** Universidad Estatal Amazónica  
**Asignatura:** Programación Orientada a Objetos  

## Descripción del Proyecto
Este repositorio contiene la solución práctica de la Semana 3, implementando un sistema básico de gestión de mascotas bajo dos enfoques de desarrollo computacional:

1. **Programación Tradicional:** Ubicado en `programacion_tradicional/tradicional.py`, gestiona los datos usando un flujo secuencial estructurado en funciones independientes y captura de datos por consola.
2. **Programación Orientada a Objetos (POO):** Dividido en `programacion_poo/mascota.py` (definición de clase) y `programacion_poo/main.py` (lógica de instanciación). Modela la entidad como un objeto autónomo con sus propios atributos y métodos.

## Reflexión sobre las diferencias detectadas
* **Estructura del Código:** La programación tradicional separa drásticamente las funciones de los datos manipulados. Por el contrario, la POO encapsula de forma nativa tanto las propiedades (atributos) como los comportamientos (métodos) en una única estructura reutilizable (la clase `Mascota`).
* **Escalabilidad y Modularidad:** En el enfoque tradicional, manejar múltiples mascotas incrementaría la complejidad del paso de variables o requeriría matrices globales complejas. En el enfoque POO, generar nuevas mascotas es tan simple como instanciar nuevos objetos (`mascota1`, `mascota2`) a partir del mismo molde, promoviendo un código limpio, legible y escalable.