# Comparar dos numeros y decir cual es mayor, cual es menor o si son iguales

num1 = int(input("Indica el primer numero: "))
num2 = int(input("Indica el segundo numero: "))

numeros = [num1, num2]

maximo = max(numeros)
minimo = min(numeros)
iguales = "Si" if num1 == num2 else "No" # mejorado por IA
# iguales = num1 == num2

# if iguales == True :
#     iguales = "Si"
# else:
#     iguales = "No"

print(f"El numero mas grande es: {maximo}")
print(f"El numero mas pequeño es: {minimo}")
print(f"Los numeros son iguales? {iguales}")