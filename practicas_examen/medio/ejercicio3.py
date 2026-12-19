lista_nombres = ["ana", "PEDRO", "luCia", "MiGueL", "CARMEN"]
nombres_formateados = []

for nombre in lista_nombres:
    nombres_formateados.append(nombre.title())

nombre_largo = ""
longitud_nombre_largo = 0
for nombre in nombres_formateados:
    if len(nombre) > len(nombre_largo):
        longitud_nombre_largo = len(nombre)
        nombre_largo = nombre

contador_nombre = 0
for nombre in nombres_formateados:
    if len(nombre) > 5:
        contador_nombre += 1

print(f"Lista original: {lista_nombres}")
print(f"Lista formateada: {nombres_formateados}")
print(f"Nombre mas largo: {nombre_largo} ({longitud_nombre_largo} letras)")
print(f"Nombre con mas de 5 letras: {contador_nombre}")
