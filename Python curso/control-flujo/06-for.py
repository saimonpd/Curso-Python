buscar = 10
for numero in range(5):  # range5 es un iterable
    print(numero)
    if numero == buscar:
        print("encontrado", buscar)
        break
else:
    print("No encontrado")

for char in "Ultimate python":
    print(char)
