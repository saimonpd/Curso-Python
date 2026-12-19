# Crear un diccionario en Python para almacenar los datos de empleados de una empresa.
# La clave será su número de legajo y en su valor almacenar una lista con el nombre, profesión y sueldo. [(identificador), (tupla info)]
# Desarrollar las siguientes funciones:
# 1) Carga de datos de empleados.
# 2) Permitir modificar el sueldo de un empleado.
# Ingresamos su número de legajo para buscarlo.
# 3) Mostrar todos los datos de empleados que tienen una profesión de "analista de sistemas"

def carga_datos():
    informacion = {}
    continua = "s"
    while continua == "s":
        nombre_empleado = input("Introduzca el nombre del empleado: ")
        identificador_empleado = int(
            input("Introduzca el identificador del empleado: "))
        profesion_empleado = input("Introduzca la profesion del empleado: ")
        sueldo_empleado = float(input("Introduzca el sueldo del empleado: "))
        informacion[identificador_empleado] = [
            nombre_empleado, profesion_empleado, sueldo_empleado]
        continua = input("¿Quiere introducir otro empleado (s/n)?")
        if continua == "n":
            break
    return informacion


def modificar_sueldo(informacion):
    identificador_empleado = int(
        input("Introduzca el identificador del empleado para modificar su sueldo: "))
    if identificador_empleado in informacion:
        nuevo_sueldo = input("Introduzca el nuevo sueldo: ")
        informacion[identificador_empleado][2] = nuevo_sueldo
        print("El sueldo se actualizo correctamente.")
    else:
        print(
            f"No se encontro al empleado con identificador {identificador_empleado}")
    return informacion


def buscar_profesion(informacion):
    busqueda_profesion = input("Introduzca la profesion que busca: ")
    for identificador_empleado, datos in informacion.items():
        nombre, profesion, sueldo = datos
        if profesion == busqueda_profesion:
            print(
                f"ID: {identificador_empleado}, Nombre: {nombre}, Sueldo: {sueldo} ")
        else:
            print("No se encontraron empleados con la profesion especificada.")


informacion = carga_datos()
informacion = modificar_sueldo(informacion)
print(informacion)
buscar_profesion(informacion)
