# Almacenar en una lista 5 empleados, cada elemento de la lista es una sub lista con el nombre del empleado
# junto a sus últimos tres sueldos (estos tres valores en una tupla)
# El programa debe tener las siguientes funciones:
# 1)Carga de los nombres de empleados y sus últimos tres sueldos.
# 2)Imprimir el monto total cobrado por cada empleado.
# 3)Imprimir los nombres de empleados que tuvieron un ingreso trimestral mayor a 10000 en los últimos tres meses.
# Tener en cuenta que la estructura de datos si se carga por asignación debería ser similar a:

def carga_empleados():
    sueldos = []
    while True:
        nombre_empleado = input(
            "Introduzca el nombre del empleado (exit para salir): ")
        if nombre_empleado == "exit":
            break
        lista_sueldos = []
        while True:
            sueldo_empleado = int(
                input("Introduzca los sueldos del empleado (0 para salir): "))
            if sueldo_empleado == 0:
                break
            lista_sueldos.append(sueldo_empleado)
        sueldos.append((nombre_empleado, lista_sueldos))

    return sueldos


def total_cobrado(sueldos):
    for empleado, lista_sueldos in sueldos:
        print(f"{empleado} cobro un total de {sum(lista_sueldos)}")


def calculo_supera_ingreso(sueldos):
    for empleado, lista_sueldos in sueldos:
        total_sueldo = sum(lista_sueldos)
        if total_sueldo > 10000:
            print(f"{empleado} supero el ingreso con {total_sueldo}")


sueldos = carga_empleados()
total_cobrado(sueldos)
calculo_supera_ingreso(sueldos)
