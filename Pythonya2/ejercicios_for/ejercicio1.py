# Confeccionar un programa que lea n pares de datos, cada par de datos corresponde a la medida de la base y la altura de un triángulo. El programa deberá informar:
# a) De cada triángulo la medida de su base, su altura y su superficie.
# b) La cantidad de triángulos cuya superficie es mayor a 12.

cantidad = 0
n=int(input("¿Cuantos triangulos habra?"))
for f in range (n):
    base=int(input("¿Cual es la base?"))
    altura=int(input("¿Cual es la altura?"))
    superficie= base*altura/2
    print(f"Base: {base}, Altura: {altura}, Superficie: {superficie}")
    if superficie>12:
        cantidad=cantidad+1

print(f"Hay {cantidad} triángulos cuya superficie es mayor a 12")
