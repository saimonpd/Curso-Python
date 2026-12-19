valor = float(input("Ingrese el numero con dos digitos (1.99)"))
valor_entero = int(valor)

if valor != valor_entero:
    print("Es un numero con dos decimales")
else:
    print("No es un numero con dos decimales")
