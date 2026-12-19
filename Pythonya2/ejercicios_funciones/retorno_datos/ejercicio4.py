# En el bloque principal del programa cargar los lados de dos rectángulos
# luego mostrar cual de los dos tiene una superficie mayor.

def retornar_superficie(lado1, lado2):
    return lado1 * lado2


rectangulos = []

for k in range(2):
    lados_rect = []
    for f in range(2):
        lado = int(input(f"Introduzca el lado {f+1} del rectangulo {k+1}"))
        lados_rect.append(lado)
    rectangulos.append(lados_rect)

superficie1 = retornar_superficie(rectangulos[0][0], rectangulos[0][1])
superficie2 = retornar_superficie(rectangulos[1][0], rectangulos[1][1])

if superficie1 > superficie2:
    print(f"El primer rectángulo tiene mayor superficie: {superficie1}")
elif superficie2 > superficie1:
    print(f"El segundo rectángulo tiene mayor superficie: {superficie2}")
else:
    print(f"Ambos rectángulos tienen la misma superficie: {superficie1}")
