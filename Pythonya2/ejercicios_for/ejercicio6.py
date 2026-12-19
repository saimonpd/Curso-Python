# Escribir un programa que pida ingresar coordenadas (x,y) que representan puntos en el plano.
# Informar cuántos puntos se han ingresado en el primer, segundo, tercer y cuarto cuadrante. 
# Al comenzar el programa se pide que se ingrese la cantidad de puntos a procesar.
n = int(input("Introduzca cuantas coordenadas va a ingresar: "))
cuadro1 = 0
cuadro2 = 0
cuadro3 = 0
cuadro4 = 0

for f in range (n):
    CX = int(input("Ingrese la coordenada X: "))
    CY = int(input("Ingrese la coordenada Y: "))
    if CX >0 and CY >0:
        cuadro1 = cuadro1+1
    elif CX <0 and CY >0:
        cuadro2 = cuadro2+1
    elif CX <0 and CY<0:
        cuadro3 = cuadro3+1
    else:
        cuadro4 = cuadro4+1

print(f"Se ha ingresado coordenadas: {cuadro1} en el primer cuadro, {cuadro2} en el segundo cuadro, {cuadro3} en el tercer cuadro y {cuadro4} en el cuadro restante")