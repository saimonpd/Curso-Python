# Confeccionar un programa que genere un número aleatorio entre 1 y 100 y no se muestre.
# El operador debe tratar de adivinar el número ingresado.
# Cada vez que ingrese un número mostrar un mensaje
# "Gano" si es igual al generado o "El número aleatorio es mayor" o "El número aleatorio es menor".
# Mostrar cuando gana el jugador cuantos intentos necesitó.

import random

numero_aleatorio = random.randint(1, 100)
print(numero_aleatorio)

numero_adivinanza = int(input("Introduzca un numero aleatorio del 1 al 100: "))

if numero_adivinanza == numero_aleatorio:
    print("Ganaste.")
elif numero_adivinanza >= numero_aleatorio:
    print("El numero es menor.")
else:
    print("El numero es mayor.")
