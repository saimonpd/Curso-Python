# Elaborar una función que reciba tres enteros y nos retorne el valor promedio de los mismos.

def calculador_promedio(v1, v2, v3):
    promedio = (v1*v2*v3) / 3
    return promedio


v1 = int(input("Introduzca primer valor: "))
v2 = int(input("Introduzca segundo valor: "))
v3 = int(input("Introduzca tercer valor: "))
resultado = calculador_promedio(v1, v2, v3)
print(f"El promedio de los valores es {resultado}")
