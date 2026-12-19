# Desarrollar un programa que cree una lista de 50 elementos.
# El primer elemento es una lista con un elemento entero, el segundo elemento es una lista de dos elementos etc.
# La lista debería tener esta estructura y asignarle esos valores a medida que se crean los elementos:
# [[1], [1,2], [1,2,3], [1,2,3,4], [1,2,3,4,5], etc....]

lista = []

cantidad_numeros = int(input("Introduzca cuantos numeros quieres añadir: "))

for f in range(cantidad_numeros):
    lista_temp = []
    numero = 0
    while True:
        numero = int(input("Introduzca los numeros: "))
        if numero == 0:
            break
        lista_temp.append(numero)

    lista.append(lista_temp)

print(lista)
