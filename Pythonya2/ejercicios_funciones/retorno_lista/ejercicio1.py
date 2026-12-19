# En una empresa se almacenaron los sueldos de 10 personas.
# Desarrollar las siguientes funciones y llamarlas desde el bloque principal:
# 1) Carga de los sueldos en una lista.
# 2) Impresión de todos los sueldos.
# 3) Cuántos tienen un sueldo superior a $4000.
# 4) Retornar el promedio de los sueldos.
# 5) Mostrar todos los sueldos que están por debajo del promedio.

def carga_sueldos():
    cantidad_empleados = 10
    sueldos = []
    for empleado in range(cantidad_empleados):
        sueldos.append(
            int(input(f"Introduzca el sueldo del empleado {empleado+1}: ")))
    return sueldos


def imprimir_sueldos(sueldos):
    for f in range(len(sueldos)):
        print(f"Sueldo del empleado {f+1}: {sueldos[f]}")


def sueldo_superior(sueldos):
    contador = 0
    for f in range(len(sueldos)):
        if sueldos[f] > 4000:
            contador += 1

    return contador


def promedio_sueldos(sueldos):
    suma = 0
    for f in range(len(sueldos)):
        suma += sueldos[f]
    return suma/len(sueldos)


def sueldos_inferiores(sueldos, promedio):
    for f in range(len(sueldos)):
        if sueldos[f] < promedio:
            print(f"Sueldo {sueldos[f]} esta por debajo de la media")

# bloque principal


sueldos = carga_sueldos()


print("Sueldos cargados")
imprimir_sueldos(sueldos)

cantidad = sueldo_superior(sueldos)
print(f"Cantidad de empleados con un sueldo superior: {cantidad}")

promedio = promedio_sueldos(sueldos)
print(f"El promedio de sueldos es: {promedio}")

print("Sueldos debajo de la media")
sueldos_inferiores(sueldos, promedio)
