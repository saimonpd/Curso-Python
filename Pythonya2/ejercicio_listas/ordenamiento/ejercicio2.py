# Solicitar por teclado la cantidad de empleados que tiene la empresa.
# Crear y cargar una lista con todos los sueldos de dichos empleados.
# Imprimir la lista de sueldos ordenamos de menor a mayor.

cantidad_empleados = int(input("Cuantos empleados: "))

lista_empleados = []
lista_sueldos = []

# Recoge informacion para las listas
for f in range(cantidad_empleados):
    lista_empleados.append((input("Introduzca el empleado: ")))
    lista_sueldos.append(float(input("Introduzca el suelo: ")))

# Ordena sueldos
for f in range(cantidad_empleados):
    for k in range(cantidad_empleados):

        if lista_sueldos[f] < lista_sueldos[k]:
            aux = lista_sueldos[k]
            lista_sueldos[f] = lista_sueldos[k]
            lista_sueldos[k] = aux
            aux_str = lista_empleados[k]
            lista_empleados[f] = lista_empleados[k]
            lista_empleados[k] = aux_str

print(lista_empleados, lista_sueldos)
