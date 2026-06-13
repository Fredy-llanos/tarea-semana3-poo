# Tarea Semana 3: Definición de Clase (POO)
# Estudiante: Fredy Rodrigo Llanos Verdezoto

class Mascota:
    # Método constructor para inicializar los atributos requeridos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar la información del objeto
    def mostrar_informacion(self):
        print(f"Mascota: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    # Método para demostrar abstracción y comportamiento del objeto
    def hacer_sonido(self):
        especie_limpia = self.especie.lower().strip()
        if especie_limpia == "perro":
            print(f"{self.nombre} dice: ¡Guau guau!")
        elif especie_limpia == "gato":
            print(f"{self.nombre} dice: ¡Miau miau!")
        else:
            print(f"{self.nombre} hace un sonido característico de su especie.")