nota1 = int(input("Ingresa la primera nota: "))
nota2 = int(input("Ingresa la segunda nota"))
nota3 = int(input("Ingresa la tercera nota"))

suma = nota1 + nota2 + nota3
promedio = suma/3

if promedio >= 7:
    print("Promociona")
else:
    print("No promociona")
