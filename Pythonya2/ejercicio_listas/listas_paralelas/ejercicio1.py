# Crear y cargar dos listas con los nombres de 5 productos en una y sus respectivos precios en otra.
# Definir dos listas paralelas.
# Mostrar cuantos productos tienen un precio mayor al primer producto ingresado.

productos = []
precios = []

for x in range(5):
    productos.append(input("Introduzca los productos: "))
    precios.append(int(input("Introduzca los precios: ")))

contador = 0

for x in range(5):
    if precios[0] > precios[x]:
        print(f'{productos[x]} {precios[x]}')
        contador += 1

print(
    f"Cantidad de productos que tienen un precio mayor que el primer producto son {contador}")
