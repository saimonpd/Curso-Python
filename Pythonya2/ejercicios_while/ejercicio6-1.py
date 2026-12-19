# Realizar un programa que permita cargar dos listas de 15 valores cada una. 
# Informar con un mensaje cual de las dos listas tiene un valor acumulado mayor (mensajes "Lista 1 mayor", "Lista 2 mayor", "Listas iguales")
# Tener en cuenta que puede haber dos o más estructuras repetitivas en un algoritmo.
lista1 = 1
lista2 = 1

while lista1>=15:
    lista1=lista1+1

while lista2>=15:
    lista2=lista2+1

if lista1 > lista2:
    print("La lista 1 es mayor")
elif lista1 < lista2:
    print("La lista 2 es mayor")
else:
    print("Las listas son iguales")