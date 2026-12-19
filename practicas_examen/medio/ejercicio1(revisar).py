lista_ventas = [120, 85, 200, 150, 90, 175, 130]

total_ventas = sum(lista_ventas)
promedio = sum(lista_ventas) / 7

# Cuando fue el dia con mayores ventas
venta_mayor = 0
venta_dia_mayor = 0
for ventas in lista_ventas:
    if ventas > venta_mayor:
        venta_mayor = ventas
        venta_dia_mayor += 1

# Cuando fue el dia con menores ventas
venta_menor = 100000
venta_dia_menor = 0
for venta in lista_ventas:
    if venta < venta_menor:
        venta_menor = venta
        venta_dia_menor += 1

# Calcular cuantas veces superaron las 100 ventas
cuenta_dias = 0
for venta in lista_ventas:
    if venta >= 100:
        cuenta_dias += 1

print(f"El total de ventas es: {total_ventas}")
print(f"Las ventas promedio es: {promedio}")
print(f"La venta mayor es del dia {venta_dia_mayor} con {venta_mayor} ventas")
print(f"La venta menor es del dia {venta_dia_menor} con {venta_menor} ventas")
print(f"Han habido {cuenta_dias} dias con mas de 100 ventas.")

# Los dias del mayor y menor estan mal.
