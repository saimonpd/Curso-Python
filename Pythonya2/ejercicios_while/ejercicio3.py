#En una empresa trabajan n empleados cuyos sueldos oscilan entre
# $100 y $500, realizar un programa que lea los sueldos 
# que cobra cada empleado e informe cuántos empleados cobran 
# entre $100 y $300 y cuántos cobran más de $300. Además el programa 
# deberá informar el importe que gasta la empresa en sueldos al personal.


cantidad = 0 
cantidad2 = 0
x = 1
n = int(input("Cuantas personas habran: "))

while x<=n:
    sueldos=int(input("Introduzca el sueldo: "))
    if sueldos<=300:
        cantidad=cantidad+1
    else:
        cantidad2=cantidad2+1
    x=x+1
print(cantidad)
print(cantidad2)