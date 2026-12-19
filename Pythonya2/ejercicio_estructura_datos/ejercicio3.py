# Definir una lista que almacene por asignación los nombres de 5 personas.
# Contar cuantos de esos nombres tienen 5 o más caracteres.

nombres = ["Pablo", "pablito", "gordito", "calvito", "guapo"]
contador = 0

for nombre in nombres:
    if len(nombre) >= 5:
        contador += 1

if contador <= 1:
    print(f"Hay {contador} nombre con 5 o mas caracteres")
else:
    print(f"Hay {contador} nombres con 5 o mas caracteres")
