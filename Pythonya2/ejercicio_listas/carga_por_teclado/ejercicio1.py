# Almacenar en una lista los sueldos (valores float) de 5 operarios.
# Imprimir la lista y el promedio de sueldos.

operarios = int(input("Introduzca cuantos sueldos quieres calcular: "))
x = 0
lista_sueldos = []
while x < operarios:
    lista_sueldos.append(float(input("Introduzca sueldo: ")))
    x = x+1

sumalista = sum(lista_sueldos)


promedio = sumalista/operarios

print(f"El promedio de sueldo es {promedio}")
