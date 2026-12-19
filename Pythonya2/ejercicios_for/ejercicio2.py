#Desarrollar un programa que solicite la carga de 10 números e imprima la suma de los últimos 5 valores ingresados.

suma = 0
for f in range(10):
    numero = int(input("Introduzca un numero"))
    if f >= 5:
        suma = suma+numero
print(f"La suma de los 5 valores es {suma}")