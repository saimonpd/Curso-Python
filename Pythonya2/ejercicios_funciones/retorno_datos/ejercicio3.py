# Confeccionar una función que calcule la superficie de un rectángulo y la retorne
# la función recibe como parámetros los valores de dos de sus lados
def retornar_superficie(lado1, lado2):
    area = lado1*lado2
    return area


lado1 = int(input("Introduzca el valor de un lado: "))
lado2 = int(input("Introduzca el valor de otro lado: "))
resultado = retornar_superficie(lado1, lado2)
print(f"La superficie del rectangulo es: {resultado}")
