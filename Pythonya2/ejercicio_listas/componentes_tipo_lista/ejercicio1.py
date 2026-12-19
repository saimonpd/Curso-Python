# Se tiene la siguiente lista:
# Imprimir la lista.
# Luego fijar con el valor cero todos los elementos mayores a 50 del primer elemento de "lista".
# Volver a imprimir la lista.


lista = [[100, 7, 85, 8], [4, 8, 56, 25], [67, 89, 23, 1], [78, 56]]

print(lista)

for x in range(len(lista)):
    if lista[x][0] > 50:
        lista[0][0] = 0

print(lista)
