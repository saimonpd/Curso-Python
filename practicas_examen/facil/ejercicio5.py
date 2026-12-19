num1 = int(input("Introduzca el primer numero: "))
num2 = int(input("Introduzca el segundo numero: "))
num3 = int(input("Introduzca el tercer numero: "))

numero_mayor = 0

if num1 < num2:
    numero_mayor = num2
else:
    numero_mayor = num1

if numero_mayor < num3:
    numero_mayor = num3

print(f"El numero mayor es: {numero_mayor}")

numero_menor = 0

if num1 < num2:
    numero_menor = num1
else:
    numero_menor = num2
if numero_menor > num3:
    numero_menor = num3

print(f"El numero menor es: {numero_menor}")

promedio = (num1+num2+num3)/3
print(f"El promedio de los numeros es: {promedio}")
