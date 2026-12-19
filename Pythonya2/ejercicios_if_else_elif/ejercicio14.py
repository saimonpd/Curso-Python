sueldo = float(input("Cual es el sueldo"))
antiguedad = int(input("Cual es la antiguedad"))

if sueldo <= 500 and antiguedad >= 10:
    aumento = sueldo*1.20
    print(f"Se aplica un 20%, en total {aumento}")
elif sueldo <= 500 and antiguedad <= 10:
    aumento = sueldo*1.05
    print(f"Se aplica un 5%, en total {aumento}")
elif sueldo >= 500:
    print(sueldo)
