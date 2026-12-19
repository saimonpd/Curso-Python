# Desarrollar una función que reciba una lista de string y nos retorne el que tiene más caracteres.
# Si hay más de uno con dicha cantidad de caracteres debe retornar el que tiene un valor de componente más baja.
# En el bloque principal iniciamos por asignación la lista de string:

def cantidad_caracteres(palabras):
    mayor = palabras[0]
    max_largo = len(palabras[0])

    for palabra in palabras:
        if len(palabra) > max_largo:
            mayor = palabra
            max_largo = len(palabra)

    return mayor


palabras = ["enero", "febrero", "marzo", "abril", "mayo", "junio"]
print(f"Palabra con más caracteres: {cantidad_caracteres(palabras)}")
