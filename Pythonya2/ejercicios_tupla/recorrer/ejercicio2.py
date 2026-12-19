# Almacenar los nombres de 5 productos y sus precios.
# Utilizar una lista y cada elemento una tupla con el nombre y el precio.
# Desarrollar las funciones:
# 1) Cargar por teclado.
# 2) Listar los productos y precios.
# 3) Imprimir los productos con precios comprendidos entre 10 y 15.

def carga_informacion():
    lista_productos = []
    cantidad_productos = int(input("Cuantos productos quieres detallar: "))
    for producto in range(cantidad_productos):
        nombre_producto = input("Introduzca el nombre del producto: ")
        precio_producto = int(input("Introduzca el precio del producto: "))
        lista_productos.append((nombre_producto, precio_producto))
    return lista_productos


def impresion_cantidad(lista_productos):
    for producto, precio in lista_productos:
        if 10 < precio < 15:
            print(f"{producto} esta entre el rango 10-15")


lista_productos = carga_informacion()
print(lista_productos)
impresion_cantidad(lista_productos)
