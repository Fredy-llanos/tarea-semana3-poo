# Tarea Semana 3: Programación Tradicional
# Estudiante: Fredy Rodrigo Llanos Verdezoto

def registrar_mascota():
    """Solicita los datos de la mascota mediante teclado."""
    print("--- Registro de Mascota (Paradigma Tradicional) ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato, Ave): ")
    edad = input("Ingrese la edad de la mascota: ")
    return nombre, especie, edad

def mostrar_informacion(nombre, especie, edad):
    """Muestra la información registrada de forma organizada."""
    print("\n--- Información de la Mascota Registrada ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")

def main():
    # Flujo secuencial utilizando variables y funciones
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)

if __name__ == "__main__":
    main()