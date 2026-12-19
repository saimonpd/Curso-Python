# Realizar un programa que pida la carga de dos listas numéricas enteras de 4 elementos cada una.
# Generar una tercer lista que surja de la suma de los elementos de la misma posición de cada lista.
# Mostrar esta tercer lista.

# Listas
lista_numeros1 = []
lista_numeros2 = []
suma_listas = []

# Pedir numeros para las listas 1 y 2
for x in range(4):
    lista_numeros1.append(int(input("Introduzca el primer numero: ")))
    lista_numeros2.append(int(input("Introduzca el segundo numero: ")))

# Suma de lista 1 y 2, se deposita en suma_listas
for x in range(4):
    suma_listas.append([lista_numeros1[x] + lista_numeros2[x]])

# Impresion de la suma_listas
print(
    f"La suma de los numeros de la misma posicion de cada lista es: {suma_listas}")
