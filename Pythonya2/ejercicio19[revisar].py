num1 = float(input("Introduza el primer numero"))
num2 = float(input("Introduzca el segundo numero"))
num3 = float(input("Introduzca el tercer numero"))

numero = [num1, num2, num3]

mayor = max(numero)
menor = min(numero)

print(f"El numero mayor es {mayor}")
print(f"El numero menor es {menor}")

# la sintaxis de abajo me servira para algo?/no lo entiendo muy bien
# num1 = float(input("Ingrese el primer número: "))
# num2 = float(input("Ingrese el segundo número: "))
# num3 = float(input("Ingrese el tercer número: "))

# # Encontrar el mayor
# if num1 > num2 and num1 > num3:
#     mayor = num1
# elif num2 > num1 and num2 > num3:
#     mayor = num2
# else:
#     mayor = num3

# # Encontrar el menor
# if num1 < num2 and num1 < num3:
#     menor = num1
# elif num2 < num1 and num2 < num3:
#     menor = num2
# else:
#     menor = num3

# print(f"Mayor: {mayor}")
# print(f"Menor: {menor}")
