# Confeccionar un programa con las siguientes funciones:
# 1)Cargar una lista de 5 enteros.
# 2)Retornar el mayor y menor valor de la lista mediante una tupla.
# Desempaquetar la tupla en el bloque principal y mostrar el mayor y menor.

def cargar_lista():
    lista_enteros = []
    while True:
        numero = int(input("Introduza un numero enteros(0 para salir): "))
        if numero == 0:
            break
        lista_enteros.append(numero)

    return lista_enteros


def calculo_enteros(lista_enteros):

    entero_mayor = -10
    entero_menor = 999999
    for entero in lista_enteros:

        if entero < entero_menor:
            entero_menor = entero
        if entero > entero_mayor:
            entero_mayor = entero
    tupla = (entero_mayor, entero_menor)

    return tupla


lista_enteros = cargar_lista()
print(lista_enteros)
print(calculo_enteros(lista_enteros))
