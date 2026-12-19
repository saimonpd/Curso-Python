preguntas = int(input("Introduzca el numero de preguntas"))
aciertos = int(input("Introduzca el numero de respuestas"))

porcentaje = aciertos/preguntas

if porcentaje > 0.90:
    print("Ha obtenido el nivel maximo")
elif porcentaje > 0.75:
    print("Ha obtenido el nivel medio")
elif porcentaje > 0.50:
    print("Ha obtenido el nivel regular")
else:
    print("Esta fuera del nivel")
