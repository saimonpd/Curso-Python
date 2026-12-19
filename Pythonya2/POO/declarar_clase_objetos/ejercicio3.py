# Desarrollar una clase que represente un Cuadrado y tenga los siguientes métodos:
# inicializar el valor del lado llegando como parámetro al método __init__ (definir un atributo llamado lado),
# imprimir su perímetro y su superficie.

class Cuadrado:
    def __init__(self, lado):
        self.lado = lado
        pass

    def calculo_perimetro(self):
        perimetro = self.lado*4
        print(f"El perimetro del cuadrado es: {perimetro}")

    def calculo_superficie(self):
        superficie = self.lado*self.lado
        print(f"La superficie del cuadrado es: {superficie}")


cudrado = Cuadrado(12)
cudrado.calculo_perimetro()
cudrado.calculo_superficie()
