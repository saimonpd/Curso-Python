# Cargar por teclado y almacenar en una lista las alturas de 5 personas (valores float)
# Obtener el promedio de las mismas. Contar cuántas personas son más altas que el promedio y cuántas más bajas.

personas = int(input("Introduzca el numero de personas: "))
x = 0
lista_altura = []

while x < personas:
    lista_altura.append(float(input("Introduzca la altura:")))
    x += 1

sumalista = sum(lista_altura)

promedio = sumalista/personas

print(f"El promedio de la altura es: {promedio}")
