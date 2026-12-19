# Escribe tu código aquí
precio_original = float(input("Introduzca el precio del producto: "))
descuento = float(input("Introduzca porcentaje de descuento: "))

total_descuento = precio_original*(descuento/100)
total_precio = precio_original - total_descuento

print(f"Precio del producto: {precio_original}")
print(f"Descuento: {total_descuento}")
print(f"Precio final: {total_precio}")
