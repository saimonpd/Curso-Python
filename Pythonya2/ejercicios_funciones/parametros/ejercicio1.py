# Desarrollar una funcion que reciba un string como parametro y nos muestre la cantidad de vocales.
# Llamarla desde el bloque principal del programa 3 veces con string distintos.

# Definimos la función que recibe un string como parámetro
def contar_vocales(texto):
    # Definimos las vocales
    vocales = "aeiouAEIOU"
    # Contador inicializado en 0
    contador = 0
    # Recorremos cada letra del texto
    for letra in texto:
        if letra in vocales:  # Si la letra es una vocal
            contador += 1     # Aumentamos el contador
    print(f"El texto '{texto}' tiene {contador} vocales.")


# Bloque principal del programa
contar_vocales(input("Introduzca la primera palabra: "))
contar_vocales(input("Introduzca la segunda palabra: ")
               )
contar_vocales(input("Introduzca la tercera palabra: ")
               )
