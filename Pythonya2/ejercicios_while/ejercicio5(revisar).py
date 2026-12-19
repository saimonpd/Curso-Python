# Mostrar los múltiplos de 8 hasta el valor 500. Debe aparecer en pantalla 8 - 16 - 24, etc.

valor = 8
x = 1
n = 500

while x<=n:
    valor = 8*x
    if valor>500:
        break
    print(valor)
    x=x+1

#Como la pagina queria que lo hiciese
# multiplo8=8
# while multiplo8<500:
#     print(multiplo8)
#     multiplo8=multiplo8+8