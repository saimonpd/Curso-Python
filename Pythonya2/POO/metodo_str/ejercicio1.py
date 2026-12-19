# Definir una clase llamada Punto con dos atributos x e y.
# Crearle el método especial __str__ para retornar un string con el formato (x,y).

class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        pass

    def __str__(self):
        return f"X:{self.x} y:{self.y}"
        pass


punto = Punto(2, 4)
print(punto)
