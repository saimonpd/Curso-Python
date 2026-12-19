edad = int(input("Introduzca su edad: "))

if edad>18:
    print("Eres mayor de edad")
elif edad>12 and edad<17:
    print("Eres adolescente")
else:
    print("Eres un niño")