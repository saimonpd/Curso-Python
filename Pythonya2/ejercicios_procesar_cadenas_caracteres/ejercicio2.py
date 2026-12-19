#Ingresar una oración que pueden tener letras tanto en mayúsculas como minúsculas. 
# Contar la cantidad de vocales. 
# Crear un segundo string con toda la oración en minúsculas para que sea más fácil disponer la condición que verifica que es una vocal.

oracion = input("Ingrese la oracion: ")
oracion = oracion.lower()
x = 0
cantidad = 0 

while x<len(oracion):
    if oracion[x] in "aeiou":
    #    if oracionmin[x]=="a" or oracionmin[x]=="e" or oracionmin[x]=="i" or oracionmin[x]=="o" or oracionmin[x]=="u": // Otra manera de hacerlo
        cantidad = cantidad+1
    x=x+1

print(f"Hay {cantidad} de vocales en tu oracion")
