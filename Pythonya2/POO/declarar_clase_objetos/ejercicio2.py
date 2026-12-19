# Desarrollar un programa que cargue los lados de un triángulo e implemente los siguientes métodos:
# inicializar los atributos, imprimir el valor del lado mayor y otro método que muestre si es equilátero o no.
# El nombre de la clase llamarla Triangulo.

class Triangulo:
    def __init__(self, lados, nombre=""):
        self.lados = lados
        self.nombre = nombre
        pass

    def es_equilatero(self):
        if self.lados[1] == self.lados[0] and self.lados[2] == self.lados[0]:
            print("Es un triangulo equilatero.")
        else:
            print("No es un triangulo equilatero.")


numero_lados = []
for lado in range(3):
    numero_lados.append(int(input("Introduzca los lados del triangulo: ")))
triangulo = Triangulo(numero_lados)
triangulo.es_equilatero()
