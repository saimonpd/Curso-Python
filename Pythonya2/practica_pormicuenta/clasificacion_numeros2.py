numero1 = int(input("Ingrese el primer numero"))
numero2 = int(input("Ingrese el segundo numero"))
numero3 = int(input("Ingrese el tercer numero"))

mayor = -1

if numero1 > numero2:
    mayor = numero1

else:
    mayor = numero2

if mayor < numero3:
    mayor = numero3

print(f"el mayor es: {mayor}")
