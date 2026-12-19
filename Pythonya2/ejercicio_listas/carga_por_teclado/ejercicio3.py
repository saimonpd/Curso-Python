# Una empresa tiene dos turnos (mañana y tarde) en los que trabajan 8 empleados (4 por la mañana y 4 por la tarde)
# Confeccionar un programa que permita almacenar los sueldos de los empleados agrupados en dos listas.
# Imprimir las dos listas de sueldos.


empleados_mañana = int(
    input("Introduzca cuantos empleados turnan por la mañana: "))
empleados_tarde = int(
    input("Introduzca cuantos empleados turnan por la tarde: "))
lista_sueldos_mañana = []
lista_sueldos_tarde = []
x = 0

while x < empleados_mañana:
    lista_sueldos_mañana.append(
        float(input("Introduzca el sueldo del turno de mañana: ")))
    x += 1

x = 0

while x < empleados_tarde:
    lista_sueldos_tarde.append(
        float(input("Introduzca el sueldo del turno de tarde: ")))
    x += 1

print(f"La lista de sueldos de la mañana es: {lista_sueldos_mañana}")
print(f"La lista de sueldos de la tarda es: {lista_sueldos_tarde}")
