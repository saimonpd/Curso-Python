def suma(*numeros):
    resultado = 0
    for numero in numeros:
        resultado += numero
    print(resultado)


suma(2, 5, 7)  # Iterable
suma(2, 5)  # Iterable
suma(2, 5, 8, 7, 45, 32)  # Iterable
