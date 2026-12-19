# Crear una lista y almacenar los nombres de 5 países.
# Ordenar alfabéticamente la lista e imprimirla.

lista_paises = []

for f in range(5):
    lista_paises.append(input("Introduzca un pais: "))

for f in range(5):
    for k in range(5):
        if lista_paises[f][0] < lista_paises[k][0]:
            aux = lista_paises[f]
            lista_paises[f] = lista_paises[k]
            lista_paises[k] = aux

print(lista_paises)
