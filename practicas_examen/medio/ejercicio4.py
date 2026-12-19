numero = int(input("Introduzca el numero a multiplicar: "))
numero_tabla = int(input("Introduzca hasta que numero quiere multiplicar: "))

suma = 0
for f in range(numero_tabla):
    multiplicacion = numero*(f+1)
    print(multiplicacion)
    suma += multiplicacion

print(f"La suma de todos los resultados es: {suma}")
