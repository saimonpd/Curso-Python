# Elaborar una función que nos retorne el perímetro de un cuadrado pasando como parámetros el valor de un lado.

def calculadora_perimetro(lado):
    perimetro = lado*4
    return perimetro


lado = int(input("Introduzca un lado del perimetro: "))
perimetro = calculadora_perimetro(lado)
print(f"El perimetro del cuadrado es {perimetro}")
