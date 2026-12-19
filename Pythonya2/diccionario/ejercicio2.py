# Se desea almacenar los datos de 3 alumnos.
# Definir un diccionario cuya clave sea el número de documento del alumno.
# Como valor almacenar una lista con componentes de tipo tupla donde almacenamos nombre de materia y su nota.
# Crear las siguientes funciones:
# 1) Carga de los alumnos (de cada alumno solicitar su dni y los nombres de las materias y sus notas)
# 2) Listado de todos los alumnos con sus notas
# 3) Consulta de un alumno por su dni, mostrar las materias que cursa y sus notas.

def cargar_datos():
    diccionario = {}
    lista_materias = ()
    while True:
        nombre_alumno = input(
            "Introduzca el nombre del alumno (exit para salir): ")
        if nombre_alumno == "exit":
            break
        dni_alumno = int(input("Introduzca el DNI del aumno: "))
        lista_materias = []
        while True:
            materia_alumno = input(
                "Introduzca el nombre de la materia (exit para salir): ")
            if materia_alumno == "exit":
                break
            nota_materia = int(input("Introduzca la nota de la materia: "))
            lista_materias.append((materia_alumno, nota_materia))

        diccionario[dni_alumno] = (nombre_alumno, lista_materias)
    return diccionario


def impresion_alumnos(diccionario):
    print("Datos del diccionario")
    for datos in diccionario:
        print(datos, diccionario[datos])


def consulta_datos(diccionario):
    identificacion = int(input("Introduzca la identificacion del alumno: "))
    if identificacion in diccionario:
        print(
            f"Los datos del alumno {diccionario[identificacion][0]} es {diccionario[identificacion][1]}")


diccionario = cargar_datos()
impresion_alumnos(diccionario)
consulta_datos(diccionario)
