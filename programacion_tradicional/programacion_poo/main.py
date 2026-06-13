# Tarea Semana 3: Instanciación de Objetos (POO)
# Estudiante: Fredy Rodrigo Llanos Verdezoto

from mascota import Mascota

def main():
    print("--- Gestión de Mascotas (Paradigma Orientado a Objetos) ---")
    
    # Instanciación del primer objeto Mascota
    mascota1 = Mascota("Max", "Perro", 3)
    
    # Instanciación del segundo objeto Mascota
    mascota2 = Mascota("Luna", "Gato", 2)
    
    # Ejecución de los métodos para la primera mascota
    print("\nEvaluando primera instancia:")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    # Ejecución de los métodos para la segunda mascota
    print("\nEvaluando segunda instancia:")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

if __name__ == "__main__":
    main()