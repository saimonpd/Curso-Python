# Confeccionar un programa que permita:
# 1) Cargar una lista de 10 elementos enteros.
# 2) Generar dos listas a partir de la primera. En una guardar los valores positivos y en otra los negativos.
# 3) Imprimir las dos listas generadas.

def carga_elementos():
    cantidad_numeros = int(input("Introduzca la cantidad de numeros: "))
    lista = []
    for f in range(cantidad_numeros):
        lista.append(int(input(f"Introduzca el {f+1}º numero:")))
    return lista


def ordenar_listas(lista):
    lista_positivos = []
    lista_negativos = []
    for f in range(len(lista)):
        if lista[f] >= 0:
            lista_positivos.append(lista[f])
        else:
            lista_negativos.append(lista[f])
    return lista_positivos, lista_negativos


# bloque principal
lista = carga_elementos()
positivos, negativos = ordenar_listas(lista)

print("\n--- Lista de positivos ---")
print(positivos)

print("\n--- Lista de negativos ---")
print(negativos)
