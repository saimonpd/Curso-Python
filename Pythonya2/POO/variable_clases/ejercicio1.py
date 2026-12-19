# Plantear una clase llamada Jugador.
# Definir en la clase Jugador los atributos nombre y puntaje, y los métodos __init__, imprimir y pasar_tiempo
# (que debe reducir en uno la variable de clase).
# Declarar dentro de la clase Jugador una variable de clase que indique cuantos minutos falta para el fin de juego
# (iniciarla con el valor 30)
# Definir en el bloque principal dos objetos de la clase Jugador.
# Reducir dicha variable hasta llegar a cero.

class Jugador():
    tiempo = 30

    def __init__(self, nombre, puntaje):
        self.nombre = nombre
        self.puntaje = puntaje
        pass

    def imprimir(self):
        print(Jugador.tiempo)

    def pasar_tiempo(self):
        Jugador.tiempo -= 1


jugador1 = Jugador("Juan", 1000)
jugador2 = Jugador("Pablo", 1200)
jugador2.imprimir()
for jugador in range(int(Jugador.tiempo/2)):
    jugador1.pasar_tiempo()
    jugador2.pasar_tiempo()

jugador1.imprimir()
