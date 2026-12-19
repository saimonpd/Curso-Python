#Confeccionar un programa que solicite la carga de 10 valores reales por teclado. 
# Mostrar al final su suma. 
# Definir varias líneas de comentarios indicando el nombre del programa, el programador y la fecha de la última modificación. 
# Utilizar el caracter # para los comentarios.

valor = 10 # Se define cuantos numeros queremos pedir
suma = 0 # Calculo de la suma de los numeros pedidos

for f in range(valor): # Condicional repetitva para pedir 10 numeros
    valor = int(input("Introduzca el valor: ")) # Solicitamos los valores
    suma = valor + suma # Sumamos los valores y lo añadimos a la suma

print(f"La suma total es: {suma}") # Enseñamos el total de la suma al cliente