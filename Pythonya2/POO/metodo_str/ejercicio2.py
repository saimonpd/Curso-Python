# Declarar una clase llamada Familia.
# Definir como atributos el nombre del padre, madre y una lista con los nombres de los hijos.
# Definir el método especial __str__ que retorne un string con el nombre del padre, la madre y de todos sus hijos.

class Familia:
    def __init__(self, padre, madre, hijos=[]):
        self.padre = padre
        self.madre = madre
        self.hijos = hijos
        pass

    def __str__(self):

        return f"padre: {self.padre},madre: {self.madre} hijos: {self.hijos}"
        pass
