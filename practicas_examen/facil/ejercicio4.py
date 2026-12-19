figura = input(
    "Introduzca la figura que quiere calcular su área (circulo, rectangulo, cuadrado)")

if figura == "circulo":
    radio_circulo = float(input("Introduzca el radio del circulo: "))
    area = 3.1416 * (radio_circulo**2)
    print(f"El area del circulo es {area}")

if figura == "rectangulo":
    base = float(input("Introduzca la base del rectangulo: "))
    altura = float(input("Introduzca la altura del rectangulo: "))
    area = base * altura
    print(f"El area del rectangulo es {area}")

if figura == "cuadrado":
    lado = float(input("Introduzca el lado del cuadrado: "))
    area = lado**2
    print(f"El area del cuadrado es {area}")
