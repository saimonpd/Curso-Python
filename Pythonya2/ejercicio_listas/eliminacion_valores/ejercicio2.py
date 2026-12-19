# Crear una lista de 5 enteros y cargarlos por teclado.
# Borrar los elementos mayores o iguales a 10 y generar una nueva lista con dichos valores.

cantidad_numeros = int(
    input(("Introduzca la cantidad de numeros que querra: ")))

lista_numeros = []
lista_nueva = []

for f in range(cantidad_numeros):
    lista_numeros.append(int(input("Introduzca un numero:")))

for f in range(len(lista_numeros) - 1, -1, -1):
    if lista_numeros[f] >= 10:
        valor = lista_numeros[f]
        lista_numeros.pop(f)
        lista_nueva.append(valor)

print(lista_numeros)
print(lista_nueva)
