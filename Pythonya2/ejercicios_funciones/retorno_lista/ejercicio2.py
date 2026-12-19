# Desarrollar una aplicación que permita ingresar por teclado los nombres de 5 artículos y sus precios.
# Definir las siguientes funciones:
# 1) Cargar los nombres de articulos y sus precios.
# 2) Imprimir los nombres y precios.
# 3) Imprimir el nombre de artículo con un precio mayor
# 4) Ingresar por teclado un importe y luego mostrar todos los artículos con un precio menor igual al valor ingresado.

def carga_nombres_precios():
    lista_nombres = []
    lista_precios = []
    cantidad_productos = int(
        input("Introduzca la cantidad de productos a detallar: "))
    for f in range(cantidad_productos):
        lista_nombres.append(input("Introduzca el nombre del producto: "))
        lista_precios.append(int(input("Introduzca el precio del producto: ")))
    return lista_nombres, lista_precios


def imprimir_nombres_precios(lista_nombres, lista_precios):
    for f in range(len(lista_nombres)):
        print(
            f"El producto {lista_nombres[f]} tiene {lista_precios[f]} de precio.")


def imprimir_mayor(lista_nombres, lista_precios):
    mayor = lista_precios[0]
    producto_mayor = lista_nombres[0]
    for f in range(len(lista_precios)):
        if lista_precios[f] > mayor:
            mayor = lista_precios[f]
            producto_mayor = lista_nombres[f]
    print(f"El producto mas caro es {producto_mayor} con un precio de {mayor}")


def ingresar_teclado(lista_nombres, lista_precios):
    importe = int(input("Introduzca un valor: "))
    for f in range(len(lista_precios)):
        if lista_precios[f] <= importe:
            print(
                f"El articulo {lista_nombres[f]} tiene un valor menor o igual al ingresado con {lista_precios[f]}")


# bloque principal
lista_nombres, lista_precios = carga_nombres_precios()

print("\n--- Lista de productos ---")
imprimir_nombres_precios(lista_nombres, lista_precios)

print("\n--- Producto más caro ---")
imprimir_mayor(lista_nombres, lista_precios)

print("\n--- Productos menores o iguales al importe ingresado ---")
ingresar_teclado(lista_nombres, lista_precios)
