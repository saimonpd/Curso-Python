# Cargar una lista con 5 elementos enteros.
# Ordenarla de menor a mayor y mostrarla por pantalla, luego ordenar de mayor a menor e imprimir nuevamente.

lista_enteros = []
lista_mayor = []
lista_menor = []

for f in range(5):
    lista_enteros.append(int(input("Introduzca un numero entero: ")))

for f in range(5):
    for k in range(5):
        if lista_enteros[f] < lista_enteros[k]:
            aux = lista_enteros[f]
            lista_enteros[f] = lista_enteros[k]
            lista_enteros[k] = aux

lista_enteros = lista_menor

for f in range(5):
    for k in range(5):
        if lista_enteros[f] > lista_enteros[k]:
            aux = lista_enteros[f]
            lista_enteros[f] = lista_enteros[k]
            lista_enteros[k] = aux

lista_enteros = lista_mayor
print(lista_mayor)
print(lista_menor)
