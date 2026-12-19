# Definir una función que cargue una lista con palabras y la retorne.
# Luego otra función tiene que mostrar todas las palabras de la lista que tienen más de 5 caracteres.

def cargar_lista():
    lista_palabras = []
    cantidad_palabras = int(
        input("Inserte la cantidad de palabras que vas a poner: "))
    for palabra in range(cantidad_palabras):
        lista_palabras.append(input("Introduzca una palabra: "))
    return lista_palabras


def mayor_5(lista_palabras):
    lista_mayor = []
    for palabra in lista_palabras:
        if len(palabra) > 5:
            lista_mayor.append(palabra)
    return lista_mayor


palabras = cargar_lista()
mayores = mayor_5(palabras)
print(mayores)
