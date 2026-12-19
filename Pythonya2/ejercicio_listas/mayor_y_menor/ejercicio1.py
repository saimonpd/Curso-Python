# Ingresar por teclado los nombres de 5 personas y almacenarlos en una lista.
# Mostrar el nombre de persona menor en orden alfabético

lista_nombres = []
x = 0

while x < 5:
    lista_nombres.append(input("Introduzca un nombre: "))
    x += 1

print(f"El nombre menor de manera alfabetica es: {min(lista_nombres)}")
