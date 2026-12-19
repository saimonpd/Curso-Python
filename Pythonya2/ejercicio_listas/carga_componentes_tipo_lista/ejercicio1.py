# Se desea saber la temperatura media trimestral de cuatro paises.
# Para ello se tiene como dato las temperaturas medias mensuales de dichos paises.
# Se debe ingresar el nombre del país y seguidamente las tres temperaturas medias mensuales.
# Seleccionar las estructuras de datos adecuadas para el almacenamiento de los datos en memoria.
# a - Cargar por teclado los nombres de los paises y las temperaturas medias mensuales.
# b - Imprimir los nombres de las paises y las temperaturas medias mensuales de las mismas.
# c - Calcular la temperatura media trimestral de cada país.
# c - Imprimir los nombres de los paises y las temperaturas medias trimestrales.
# b - Imprimir el nombre del pais con la temperatura media trimestral mayor.

# Pido cantidad de pais y temperatura para el for
cantidad_paises = int(
    input("Ingrese la cantidad de paises que va a ingresar: "))

cantidad_temperaturas = int(
    input("Introduzca la cantidad de temperaturas que va a ingresar: "))

# Listas
nombres_paises = []
temperaturas_paises = []
medias_paises = []

# Se meten los datos a dentro de las listas
for f in range(cantidad_paises):
    nombres_paises.append(input("Introduzca el nombre del pais: "))
    lista_temp = []
    for k in range(cantidad_temperaturas):
        lista_temp.append(int(input("Introduzca temperatura del pais: ")))

    temperaturas_paises.append(lista_temp)

# Calcular temperatura media de cada pais (dividir entre dos)

for f in range(cantidad_paises):  # condicional repetitiva
    suma_temperatura_pais = 0  # contador
    for k in range(cantidad_temperaturas):  # condicional repetitiva
        suma_temperatura_pais += temperaturas_paises[f][k]  # suma
    media_pais = suma_temperatura_pais / len(temperaturas_paises[f])  # media
    medias_paises.append(media_pais)  # metes la media a la lista

# Imprimir nombre de paises y temperaturas medias (promedio)
print(nombres_paises)
print(medias_paises)


# Imprimir nombre de pais con la temperatura media mayor
max_index = 0
for f in range(len(medias_paises)):
    if medias_paises[max_index] < medias_paises[f]:
        max_index = f
print(
    f'La mayor media de temperatura es de {nombres_paises[max_index]}:{medias_paises[max_index]}')
