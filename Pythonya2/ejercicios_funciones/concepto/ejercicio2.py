# Desarrollar un programa que solicite la carga de tres valores y muestre el menor.
# Desde el bloque principal del programa llamar 2 veces a dicha función (sin utilizar una estructura repetitiva)

def programa():
    num1 = int(input("Introduzca el primer numero"))
    num2 = int(input("Introduzca el segundo numero"))
    num3 = int(input("Introduzca el tercer numero"))
    valor_menor = 0
    if num1 > num2:
        valor_menor = num2
    elif num1 < num3:
        valor_menor = num1
    else:
        valor_menor = num3
    print(f"El valor menor de esos numeros es: {valor_menor}")


programa()
