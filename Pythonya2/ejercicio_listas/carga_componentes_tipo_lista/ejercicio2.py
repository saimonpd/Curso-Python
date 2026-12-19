# Definir una lista y almacenar los nombres de 3 empleados.
# Por otro lado definir otra lista y almacenar en cada elemento una sublista con los números de días del mes que el empleado faltó.
# Imprimir los nombres de empleados y los días que faltó.
# Mostrar los empleados con la cantidad de inasistencias.
# Finalmente mostrar el nombre o los nombres de empleados que faltaron menos días.

empleados = []
dias_falta = []

cantidad_empleados = int(input("Introduzca la cantidad de empleados: "))

# Se añaden datos en listas empleados y dias falta
for f in range(cantidad_empleados):
    empleados.append(input("Introduzca el nombre del empleado: "))

    lista_temp = []
    faltas = -1
    while faltas != 0:
        faltas = int(
            input("Dias de faltas de este empleado (Introducir 0 para terminar: )"))
        lista_temp.append(faltas)

    dias_falta.append(lista_temp)

# Imprimir los nombres de empleados y los días que faltó.
for f in range(cantidad_empleados):
    print(
        f"El empleado {empleados[f]}, faltó {len(dias_falta[f])} veces al trabajo")

# Mostrar los empleados con la cantidad de inasistencias.
for f in range(cantidad_empleados):
    print(f"El empleado {empleados[f]}, faltó {dias_falta[f]} al trabajo")

# Finalmente mostrar el nombre o los nombres de empleados que faltaron menos días.
max_index = 0
for f in range(len(dias_falta)):
    if len(dias_falta[max_index]) < len(dias_falta[f]):
        max_index = f
print(
    f"La media de faltas es {len(dias_falta[max_index])} del empleado: {empleados[max_index]}")
