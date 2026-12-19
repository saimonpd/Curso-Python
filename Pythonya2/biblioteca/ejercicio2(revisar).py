# Confeccionar una programa con las siguientes funciones:
# 1) Generar una lista con 4 elementos enteros aleatorios comprendidos entre 1 y 3.
# Agregar un quinto elemento con un 1.
# 2) Controlar que el primer elemento de la lista sea un 1,
# en el caso que haya un 2 o 3 mezclar la lista y volver a controlar hasta que haya un 1.
# 3) Imprimir la lista.

import random
lista_numeros = []
for f in range(4):
    numero_aleatorio = random.randint(1, 3)
    lista_numeros.append(numero_aleatorio)
lista_numeros.append(1)
while lista_numeros[0] != 1:
    random.shuffle(lista_numeros)


print(lista_numeros)
