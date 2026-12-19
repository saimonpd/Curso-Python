# Confeccionar una función que reciba una serie de edades
# Y retorne la cantidad que son mayores o iguales a 18 (como mínimo se envía un entero a la función)

def recibir_edades():
    cantidad_edades = int(
        input("Introduzca la cantidad de edades que quieres introducir: "))
    lista_edades = []
    for f in range(cantidad_edades):
        lista_edades.append(int(input("Introduzca la edad: ")))
    return (lista_edades)


def edades(lista_edades):
    mayores_edad = []
    for edad in lista_edades:
        if edad >= 18:
            mayores_edad.append(edad)
    print(f"Esta son las edades mayores o iguales a 18: {mayores_edad}")


lista_edades = recibir_edades()
edades(lista_edades)
