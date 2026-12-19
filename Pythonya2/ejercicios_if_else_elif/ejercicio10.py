llaves = input("¿Tiene las llaves? (si o no): ").lower()
gasolina = input("¿Tiene gasolina? (si o no): ").lower()
bateria = input("¿Tiene batería? (si o no): ").lower()

if llaves == "si" and (gasolina == "si" or bateria == "si"):
    print("El coche arranca correctamente")
else:
    print("El coche no pudo arrancarse")
