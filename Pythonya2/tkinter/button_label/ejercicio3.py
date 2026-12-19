# Disponer dos objetos de la clase Button con las etiquetas: "varón" y "mujer"
# al presionarse mostrar en la barra de títulos de la ventana la etiqueta del botón presionado.

import tkinter as tk
import sys


class Aplicacion:
    def __init__(self):
        self.ventana = tk.Tk("Mi programa")
        self.ventana.title("Mi ventana")

        # Botones
        self.boton_hombre = tk.Button(
            name="varon", text="varón", command=self.poner_titulo_varon)
        self.boton_hombre.grid(column=0, row=0)

        self.boton_mujer = tk.Button(
            name="mujer", text="mujer", command=self.poner_titulo_mujer)
        self.boton_mujer.grid(column=2, row=0)

        self.ventana.mainloop()

    def poner_titulo_mujer(self):
        self.ventana.title("mujer")

    def poner_titulo_varon(self):
        self.ventana.title("varon")


aplicacopn = Aplicacion()
