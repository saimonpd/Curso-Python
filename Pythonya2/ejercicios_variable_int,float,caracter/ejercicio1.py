#Realizar la carga de dos nombres de personas distintos. 
# Mostrar por pantalla luego ordenados en forma alfabética.

nombre1 = input("Introduzca el primer nombre: ")
nombre2 = input("Introduzca el segundo nombre: ")

if nombre1>nombre2:
    print(f"Primero {nombre1}, luego {nombre2}")
else:
    print(f"Primero {nombre2} luego {nombre1}")