# Crear un diccionario en Python que defina como clave el número de documento de una persona y como valor un string con su nombre.
# Desarrollar las siguientes funciones:
# 1) Cargar por teclado los datos de 4 personas.
# 2) Listado completo del diccionario.
# 3) Consulta del nombre de una persona ingresando su número de documento.

def carga_datos():
    diccionario = {}
    for persona in range(4):
        nombre_persona = input("Introduzca el nombre de la persona: ")
        id_persona = int(input("Introduce el ID de la persona: "))
        diccionario[id_persona] = nombre_persona
    return diccionario


def imprimir(diccionario):
    print("Listado de todas las personas")
    for nombre in diccionario:
        print(nombre, diccionario[nombre])


def consulta_nombre(diccionario):
    identificacion = int(input("Introduzca el ID de la persona: "))
    if identificacion in diccionario:
        print(
            f"Esa identificacion corresponde a {diccionario[identificacion]}")


diccionario = carga_datos()
imprimir(diccionario)
consulta_nombre(diccionario)
