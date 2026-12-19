# Elaborar una función que muestre la tabla de multiplicar del valor que le enviemos como parámetro.
# Definir un segundo parámetro llamado termino que por defecto almacene el valor 10.
# Se deben mostrar tantos términos de la tabla de multiplicar como lo indica el segundo parámetro.
# Llamar a la función desde el bloque principal de nuestro programa con argumentos nombrados.

def calculo_multiplicar(valor, termino=10):
    for x in range(termino):
        multi = valor * (x+1)
        print(multi)


valor = int(input("Introduzca el numero: "))
calculo_multiplicar(valor)
calculo_multiplicar(valor, 12)
