# Plantear una clase Club y otra clase Socio.
# La clase Socio debe tener los siguientes atributos: nombre y la antigüedad en el club (en años).
# En el método __init__ de la clase Socio pedir la carga por teclado del nombre y su antigüedad.
# La clase Club debe tener como atributos 3 objetos de la clase Socio.
# Definir una responsabilidad para imprimir el nombre del socio con mayor antigüedad en el club.

class Club:
    def __init__(self):
        socios = []
        for socio in range(3):
            nombre = input("Introduzca el nombre del socio: ")
            antiguedad = int(input("Introduzca la antiguedad del socio: "))
        self.socio1 = Socio(nombre, antiguedad)
        self.socio2 = Socio(nombre, antiguedad)
        self.socio3 = Socio(nombre, antiguedad)
        pass

    def mayor_antiguedad(self):
        mayor = Socio("", 0)
        if self.socio1.antiguedad > self.socio2.antiguedad:
            mayor = self.socio1
        else:
            mayor = self.socio2

        if mayor.antiguedad < self.socio3.antiguedad:
            mayor = self.socio3.antiguedad

        print(f"Mi socio mayor es {mayor.nombre}")


class Socio:
    def __init__(self, nombre, antiguedad):
        self.nombre = nombre
        self.antiguedad = antiguedad
        pass

    def cargar_datos(self):
        pass


club = Club()
club.mayor_antiguedad()
