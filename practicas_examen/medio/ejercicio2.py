lista_numeros = [12, 7, 25, 3, 18, 9, 31, 6, 14, 22]
lista_pares = []
lista_impares = []
lista_mayores_15 = []

for numero in lista_numeros:
    if numero % 2 == 0:
        lista_pares.append(numero)
    else:
        lista_impares.append(numero)
    if numero > 15:
        lista_mayores_15.append(numero)

print(f"Lista original: {lista_numeros}")
print(f"Numeros pares: {lista_pares}")
print(f"Numeros impares: {lista_impares}")
print(f"Numeros mayores: {lista_mayores_15}")
