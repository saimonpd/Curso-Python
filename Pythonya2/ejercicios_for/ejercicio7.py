# Se realiza la carga de 10 valores enteros por teclado. Se desea conocer:
# a) La cantidad de valores ingresados negativos.
# b) La cantidad de valores ingresados positivos.
# c) La cantidad de múltiplos de 15.
# d) El valor acumulado de los números ingresados que son pares.

pregunta = int(input("Ingrese cuantos valores va a añadir: "))
negativos = 0
positivos = 0
multiplos = 0
valor_acumulado = 0

for f in range (pregunta):
    valores = int(input("Ingrese el numero: "))
    if valores>0:
        positivos = positivos+1
    elif valores<0:
        negativos = negativos+1
    if valores % 15 == 0:
        multiplos = multiplos+1
    if valores % 2 == 0:
        valor_acumulado = valor_acumulado+1

print(f"En los numeros hay: {positivos} positivos, {negativos} negativos, {multiplos} multiplos de 15 y {valor_acumulado} pares")