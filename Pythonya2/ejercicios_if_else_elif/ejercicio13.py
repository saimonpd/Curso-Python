x = int(input("Escriba el eje X"))
y = int(input("Escriba el eje Y"))

if x > 0 and y > 0:
    print("El punto esta en el 1 cuadrante")
elif x < 0 and y > 0:
    print("El punto esta en el 2 cuadrante")
elif x < 0 and y < 0:
    print("El punto esta en el 3 cuadrante")
elif x > 0 and y > 0:
    print("El punto esta en el 4 cuadrante")
else:
    print("Algo ha salido mal")
