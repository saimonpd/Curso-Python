#Escribir un programa que solicite ingresar 10 notas de alumnos y nos informe cuántos tienen notas mayores o iguales a 7 y cuántos menores.

cantidad_mayor = 0
cantidad_menor = 0
x=1 
n=10 

while x<=n: # Es el contador
    notas=int(input("Ingrese las notas")) 
    if notas>=7: 
        cantidad_mayor=cantidad_mayor+1
    elif notas<7:
        cantidad_menor=cantidad_menor+1
    x=x+1
print(f"La cantidad de notas mayor a 7 es de {cantidad_mayor}")
print(f"La cantidad de notas menor a 7 es de {cantidad_menor}")
