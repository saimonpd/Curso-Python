# Se desea saber la temperatura media trimestral de cuatro paises.
# Para ello se tiene como dato las temperaturas medias mensuales de dichos paises.
# Se debe ingresar el nombre del país y seguidamente las tres temperaturas medias mensuales.
# Seleccionar las estructuras de datos adecuadas para el almacenamiento de los datos en memoria.
# a - Cargar por teclado los nombres de los paises y las temperaturas medias mensuales.
# b - Imprimir los nombres de las paises y las temperaturas medias mensuales de las mismas.
# c - Calcular la temperatura media trimestral de cada país.
# c - Imprimir los nombres de los paises y las temperaturas medias trimestrales.
# b - Imprimir el nombre del pais con la temperatura media trimestral mayor.

class Pais:
    def __init__(self):
        self.pais = input("Introduzca el nombre del pais: ")
        self.temperaturas = self.carga_temperaturas()
        self.temperatura_media = self.calculo_media_mensual()
        pass

    def carga_temperaturas(self):
        lista_temperaturas_pais = []
        print("Introduzca las temperaturas media de los 3 meses")
        for f in range(3):
            lista_temperaturas_pais.append(
                int(input(f"Introduzca la temperatura media del {f+1}º mes: ")))

        return lista_temperaturas_pais

    def calculo_media_mensual(self):
        temperatura_media = sum(self.temperaturas) / 3
        return temperatura_media

    def __str__(self):
        return f"{self.pais} tiene una media de {self.temperatura_media}"


lista_paises = []

lista_paises.append(Pais())
lista_paises.append(Pais())
lista_paises.append(Pais())

for pais in lista_paises:
    print(pais)
