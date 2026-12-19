# Realizar un programa que imprima 25 términos de la serie 11 - 22 - 33 - 44, etc. (No se ingresan valores por teclado)

numero = 11
x = 1
n = 25

while x<=n:
    numero = numero+11
    print(numero)
    x=x+1

#Como la pagina queria que lo hiciese
# x=1
# while x<=25:
#     termino = x*11
#     print(termino)
#     x=x+1