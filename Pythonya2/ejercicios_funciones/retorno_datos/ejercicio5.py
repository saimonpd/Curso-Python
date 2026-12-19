# Plantear una función que reciba un string en mayúsculas o minúsculas y retorne la cantidad de letras 'a' o 'A'.

def retornar_cantidad(palabra):
    contador = 0
    for k in range(len(palabra)):
        letra = palabra[k]
        if letra.lower() == "a":
            contador += 1
    return contador


palabra = input("Introduzca una palabra: ")
cantidad = retornar_cantidad(palabra)
print(f"La cantidad de letras a o A es {cantidad}")
