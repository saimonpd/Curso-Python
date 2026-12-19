# Confeccionar una función que reciba tres enteros y los muestre ordenados de menor a mayor.
# En otra función solicitar la carga de 3 enteros por teclado y proceder a llamar a la primer función definida.

def ordenar_imprimir(num1, num2, num3):
    lista = [num1, num2, num3]
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if lista[i] > lista[j]:
                aux = lista[i]
                lista[i] = lista[j]
                lista[j] = aux
    print(f"Numeros ordenados en la lista: {lista}")


def cargar():
    num1 = int(input("Introduzca el primer numero"))
    num2 = int(input("Introduzca el segundo numero"))
    num3 = int(input("Introduzca el tercer numero"))
    ordenar_imprimir(num1, num2, num3)


cargar()
