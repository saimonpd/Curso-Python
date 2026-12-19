edad_usuario = int(input("Introduzca la edad: "))

if edad_usuario <= 12:
    print("El usuario es menor")
elif 12 < edad_usuario <= 17:
    print("El ususario es adolescente")
elif 18 <= edad_usuario <= 64:
    print("El usuario es adulto")
else:
    print("El usuario es adulto mayor")
