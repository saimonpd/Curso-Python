# Desarrollar un programa que implemente una clase llamada Jugador.
# Definir como atributos su nombre y puntaje.
# Codificar el método especial __str__ que retorne el nombre y si es principiante (menos de 1000 puntos) o experto (1000 o más puntos)

class Jugador:
    def __init__(self, nombre, puntaje):
        self.nombre = nombre
        self.puntaje = puntaje
        pass

    def __str__(self):
        nivel = ""
        if self.puntaje >= 1000:
            nivel = "Experto"
        else:
            nivel = "Principiante"
        return f"nombre: {self.nombre} y es {nivel}"


jugador = Jugador("Manuel", 400)

print(jugador)
