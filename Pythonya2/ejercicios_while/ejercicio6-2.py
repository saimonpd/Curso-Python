# Realizar un programa que permita cargar dos listas de 15 valores cada una. 
# Informar con un mensaje cual de las dos listas tiene un valor acumulado mayor (mensajes "Lista 1 mayor", "Lista 2 mayor", "Listas iguales")
# Tener en cuenta que puede haber dos o más estructuras repetitivas en un algoritmo.

lista1 = 0
lista2 = 0
x = 1

while x<=15:
    valor=int(input("Indique el valor de la primera lista"))
    lista1=lista1+valor
    x=x+1

x=1
while x<=15:
    valor=int(input("Indique el valor de la segunda lista"))
    lista2=lista2+valor
    x=x+1

if lista1 > lista2:
    print("La lista 1 es mayor")
elif lista1 < lista2:
    print("La lista 2 es mayor")
else:
    print("Las listas son iguales")