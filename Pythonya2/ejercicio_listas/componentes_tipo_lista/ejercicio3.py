# Crear una lista por asignación con la cantidad de elementos de tipo lista que usted desee.
# Luego imprimir el último elemento de la lista principal.

lista = []

cantidad = int(
    input("Introduzca cuantos elementos quiere introducir a a lista: "))

for f in range(cantidad):
    lista.append(input("Introduzca un elemento a la lista"))

print(f"Tu lista es: {lista}")
print(f"El ultimo elemento de tu lista es: {lista[-1]}")
