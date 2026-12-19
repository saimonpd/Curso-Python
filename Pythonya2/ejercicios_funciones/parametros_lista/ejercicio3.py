# Definir una lista de enteros por asignación en el bloque principal.
# Llamar a una función que reciba la lista y nos retorne el producto de todos sus elementos.
# Mostrar dicho producto en el bloque principal de nuestro programa.

def producto_lista(lista):
    producto = 1
    for numero in lista:
        producto *= numero
    return producto


lista = []
cantidad = int(input("¿Cuántos números desea ingresar?: "))

for i in range(cantidad):
    lista.append(int(input(f"Ingrese el número {i+1}: ")))

resultado = producto_lista(lista)
print(f"El producto de todos los elementos es: {resultado}")
