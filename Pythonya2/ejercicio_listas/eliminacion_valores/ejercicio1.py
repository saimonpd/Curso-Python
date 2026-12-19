# Crear dos listas paralelas.
# En la primera ingresar los nombres de empleados y en la segunda los sueldos de cada empleado.
# Ingresar por teclado cuando inicia el programa la cantidad de empleados de la empresa.
# Borrar luego todos los empleados que tienen un sueldo mayor a 10000 (tanto el sueldo como su nombre)


lista_empleados = []
lista_sueldos = []

cantidad_empleados = int(input("Introduzca cuantos empleados habran: "))
print(f"Hay {cantidad_empleados} empleados en la empresa.")


for f in range(cantidad_empleados):
    lista_empleados.append(input("Introduzca el nombre del empleado: "))
    lista_sueldos.append(int(input("Introduzca el sueldo del empleado: ")))

for x in range(len(lista_sueldos) - 1, -1, -1):
    if lista_sueldos[x] > 10000:
        lista_sueldos.pop(x)
        lista_empleados.pop(x)
print(lista_sueldos)
print(lista_empleados)
