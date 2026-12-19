# Confeccionar una clase que permita carga el nombre y la edad de una persona.
# Mostrar los datos cargados.
# Imprimir un mensaje si es mayor de edad (edad>=18)

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        pass

    def cambiarEdad(self, edad):
        self.edad = edad

    def imprimir(self):
        print(f"Nombre: {self.nombre}")
        print(f"Nota: {self.edad}")

    def comprobar_edad(self):
        if self.edad >= 18:
            print("Es mayor")
        else:
            print("Es menor")


persona = Persona("Pepe", 23)
persona2 = Persona("Luisa", 12)
persona2.cambiarEdad(23)
persona.imprimir()
persona2.imprimir()
persona.comprobar_edad()
