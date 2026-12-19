# Realizar un programa que contenga las siguientes funciones:
# 1) Carga de una lista de 10 enteros.
# 2) Recibir una lista y retornar otra con la primer mitad (se sabe que siempre llega una lista con una cantidad par de elementos)
# 3) Imprimir una lista.

def cargar_lista():
    lista = []
    while True:
        numero = int(input("Introduzca un numero (0 para finalizar): "))
        if numero == 0:
            break
        lista.append(numero)
    return lista


def cambio_lista(lista):
    mitad_numeros = len(lista)//2
    return lista[:mitad_numeros]


lista = cargar_lista()
cambio_lista(lista)

print(lista)
