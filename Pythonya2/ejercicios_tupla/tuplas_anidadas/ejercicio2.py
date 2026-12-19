# Se tiene que cargar los votos obtenidos por tres candidatos a una elección.
# En una lista cargar en la primer componente el nombre del candidato
# Y en la segunda componente cargar una lista con componentes de tipo tupla
# con el nombre de la provincia y la cantidad de votos obtenidos en dicha provincia.
# Se deben cargar los datos por teclado,
# Pero si se cargaran por asignación tendría una estructura similar a esta:
# candidatos=[ ("juan",[("cordoba",100),("buenos aires",200)]) , ("ana", [("cordoba",55)]) , ("luis", [("buenos aires",20)]) ]
# 1) Función para cargar todos los candidatos, sus nombres y las provincias con los votos obtenidos.
# 2) Imprimir el nombre del candidato y la cantidad total de votos obtenidos en todas las provincias.

def cargar_datos_eleccion():
    lista_general = []
    nombre_candidatos = []
    votos_provincias = []

    cantidad_candidatos = int(
        input("Introduzca la cantidad de candidatos que introducira: "))
    for candidato in range(cantidad_candidatos):
        nombre_candidato = input(
            "Introduzca el nombre del candidato: ")
        nombre_candidatos.append(nombre_candidato)

        cantidad_provincias = int(
            input("Introduzca la cantidad de provincias que votaron: "))
        for provincia in range(cantidad_provincias):
            provincia_candidato = input(
                "Introduzca el nombre de la provincia: ")
            voto_provincia = int(
                input("Introduzca los votos de la provincia: "))
            votos_provincias.append((provincia_candidato, voto_provincia))
        lista_general.append((nombre_candidato, votos_provincias))
    return lista_general


general = cargar_datos_eleccion()
print(general)
