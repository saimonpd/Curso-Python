# Definir por asignación una lista con 8 elementos enteros.
# Contar cuantos de dichos valores almacenan un valor superior a 100.

numeros = [1, 2, 3, 4, 5, 6, 7, 8]
contador = 0

for numero in numeros:
    if numero > 100:
        contador += 1

print(f"Hay {contador} numeros mayores a 100.")
