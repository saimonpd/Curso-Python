# Confeccionar un programa con las siguientes funciones:
# 1)Cargar el nombre de un empleado y su sueldo.
# Retornar una tupla con dichos valores
# 2)Una función que reciba como parámetro dos tuplas con los nombres y sueldos de empleados
# y muestre el nombre del empleado con sueldo mayor.
# En el bloque principal del programa llamar dos veces a la función de carga y seguidamente
# llamar a la función que muestra el nombre de empleado con sueldo mayor.


def carga_datos_empleado():
    lista_empleados = []
    lista_sueldos = []
    while True:
        nombre = input("Introduce el nombre del empleado (exit para salir): ")
        if nombre == "exit":
            break
        lista_empleados.append(nombre)
        lista_sueldos.append(int(input("Introduce el sueldo del empleado: ")))

    return (lista_empleados, lista_sueldos)


def calculo_sueldo_mayor(tupla_empleados):

    sueldo_mayor = -10
    nombre_sueldo_mayor = ""
    for (nombre, sueldo) in zip(tupla_empleados[0], tupla_empleados[1]):
        if sueldo > sueldo_mayor:
            sueldo_mayor = sueldo
            nombre_sueldo_mayor = nombre

    return (nombre_sueldo_mayor, sueldo_mayor)


tupla_empleados = carga_datos_empleado()
print(calculo_sueldo_mayor(tupla_empleados))
