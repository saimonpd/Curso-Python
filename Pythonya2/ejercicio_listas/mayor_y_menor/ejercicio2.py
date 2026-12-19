# Cargar una lista con 5 elementos enteros.
# Imprimir el mayor y un mensaje si se repite dentro de la lista (es decir si dicho valor se encuentra en 2 o más posiciones en la lista)

lista_numeros = []
x = 0

while x < 5:
    lista_numeros.append(int(input("Introduzca un numero: ")))
    x += 1

mayor = max(lista_numeros)
veces = lista_numeros.count(mayor)

print(f"El mayor de los números entregados es: {mayor}")

if veces >= 2:
    print("El mayor se repite en la lista")
