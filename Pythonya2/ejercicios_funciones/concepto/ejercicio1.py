# Desarrollar un programa con dos funciones.
# La primer solicite el ingreso de un entero y muestre el cuadrado de dicho valor.
# La segunda que solicite la carga de dos valores y muestre el producto de los mismos.
# LLamar desde el bloque del programa principal a ambas funciones.

def enteros():
    cantidad_numeros = int(
        input("Introduzca cuantos numeros quieres calcular su cuadrado: "))
    for f in range(cantidad_numeros):
        solicitar_numero = int(input("Introduzca un numero entero:"))
        cuadrado_numero = solicitar_numero ** 2
        print(cuadrado_numero)


def productos():
    print("Introduzca dos numeros para saber el producto que tienen los mismos")
    solicitar_numero = int(input("Introduzca el primer numero: "))
    solicitar_numero2 = int(input("Introduzca el segundo numero: "))
    producto = solicitar_numero * solicitar_numero2
    print(f"El producto de los dos numeros es: {producto}")


enteros()
productos()
