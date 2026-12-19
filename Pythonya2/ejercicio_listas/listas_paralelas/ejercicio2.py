# En un curso de 4 alumnos se registraron las notas de sus exámenes y se deben procesar de acuerdo a lo siguiente:
# a) Ingresar nombre y nota de cada alumno (almacenar los datos en dos listas paralelas)
# b) Realizar un listado que muestre los nombres, notas y condición del alumno.
# En la condición, colocar "Muy Bueno" si la nota es mayor o igual a 8, "Bueno" si la nota está entre 4 y 7, y colocar "Insuficiente" si la nota es inferior a 4.
# c) Imprimir cuantos alumnos tienen la leyenda “Muy Bueno”.

# Listas
alumnos = []
notas = []
condiciones = []

cantidad_alumnos = int(
    # Se coge la cantidad de alumnos que van a haber
    input("Indique la cantidad de alumnos que vas a introducir: "))

# Se recoge nombres/notas del alumno y se deposita dentro de la lista
for x in range(cantidad_alumnos):
    alumnos.append(input("Introduzca nombres de los alumnos: "))
    notas.append(input("Introduzca la nota del alumno"))

# Se clasifica las notas de cada alumno en la lista condiciones.
for x in range(notas):
    if notas[x] >= 8:
        condiciones.append("Muy bueno")
    elif notas[x] <= 7 or notas[x] >= 4:
        condiciones.append("Bueno")
    else:
        condiciones.append("Insuficiente")

suma_muy_buenos = 0  # Contador para las notas Muy bueno

for x in range(notas):  # Se cuentan las notas Muy bueno
    if notas[x] == "Muy bueno":
        suma_muy_buenos += 1

print(f"Hay {suma_muy_buenos} notas Muy buenos.")  # Resultado de Muy bueno
