# Crear y cargar en un lista los nombres de 5 países y en otra lista paralela la cantidad de habitantes del mismo.
# Ordenar alfabéticamente e imprimir los resultados.
# Por último ordenar con respecto a la cantidad de habitantes (de mayor a menor) e imprimir nuevamente.

lista_paises = []
lista_habitantes = []
numero_paises = int(input("Indique cuantos paises quiere introducir: "))

for f in range(numero_paises):
    lista_paises.append(input("Introduce el nombre del pais: "))
    lista_habitantes.append(int(input("Introduce los habitantes del pais: ")))

for f in range(numero_paises):
    for k in range(numero_paises):
        if lista_paises[f][0] < lista_paises[k][0]:
            aux = lista_paises[f]
            lista_paises[f] = lista_paises[k]
            lista_paises[k] = aux
            aux_hab = lista_habitantes[f]
            lista_habitantes[f] = lista_habitantes[k]
            lista_habitantes[k] = aux_hab

print(lista_habitantes)
print(lista_paises)

for f in range(numero_paises):
    for k in range(numero_paises):
        if lista_habitantes[f] < lista_habitantes[k]:
            aux = lista_habitantes[f]
            lista_habitantes[f] = lista_habitantes[k]
            lista_habitantes[k] = aux
            aux_paises = lista_paises[f]
            lista_paises[f] = lista_paises[k]
            lista_paises[k] = aux_paises

print(lista_habitantes)
print(lista_paises)
