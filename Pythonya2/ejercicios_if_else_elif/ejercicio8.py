numero = int(input("Introduzca el numero:"))

contador = 0

if numero >= 10:
    contador = 1
if numero >= 100:
    contador = 2
if numero >= 1000:
    contador = 3

print(f"El contador tiene {contador} cifras")
