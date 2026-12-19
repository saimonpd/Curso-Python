# Cargar una cadena por teclado luego:
# 1) Imprimir los dos primeros caracteres.
# 2) Imprimir los dos últimos
# 3) Imprimir todos menos el primero y el último caracter.

def carga_lista():
    lista_numeros = []
    while True:
        numero = int(input("Introduzca un numero (0 para finalizar): "))
        if numero == 0:
            break
        lista_numeros.append(numero)
    return lista_numeros


def imprimir_numeros(lista_numeros):
    print(f"Los dos primeros numeros son: {lista_numeros[0][1]}")
    print(f"Los dos ultimos numeros son: {lista_numeros[-1][-1]}")
    print(
        f"Todos menos el primero y el ultimo {lista_numeros[1:], lista_numeros[:-1]}")


lista_numeros = carga_lista()
imprimir_numeros(lista_numeros)
