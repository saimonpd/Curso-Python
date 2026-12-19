# Implementar la clase Operaciones.
# Se deben cargar dos valores enteros por teclado en el método __init__,
# calcular su suma, resta, multiplicación y división, cada una en un método, imprimir dichos resultados.

class Operaciones:
    def __init__(self, v1, v2):
        self.valor1 = v1
        self.valor2 = v2
        pass

    def calculo_suma(self):
        suma = self.valor1 + self.valor2
        print(f"La suma de los dos valores es {suma}")

    def calculo_multiplicacion(self):
        multiplicacion = self.valor1 * self.valor2
        print(f"La multplicidad de los dos valores es: {multiplicacion}")

    def calculo_division(self):
        division = self.valor1 / self.valor2
        print(f"La division de los valores es: {division}")


operaciones = Operaciones(2, 4)
operaciones.calculo_division()
operaciones.calculo_suma()
operaciones.calculo_multiplicacion()
