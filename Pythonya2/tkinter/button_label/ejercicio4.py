# Mostrar los botones del 1 al 5. Cuando se presiona mostrar en una Label todos los botones presionados hasta ese momento.

import tkinter as tk
import sys


class Aplicacion:
    def __init__(self):
        self.ventana = tk.Tk("Ejercicio 4")
        self.ventana.title("Ejercicio 4")

        # Botones
        self.botton_uno = tk.Button(
            name="boton1", text="1", command=self.funcion_boton_uno)
        self.botton_uno.grid(column=0, row=0)
        self.botton_uno_value = 0

        self.botton_dos = tk.Button(name="boton2", text="2")
        self.botton_dos.grid(column=1, row=0)

        self.botton_tres = tk.Button(name="boton3", text="3")
        self.botton_tres.grid(column=2, row=0)

        self.botton_cuatro = tk.Button(name="boton4", text="4")
        self.botton_cuatro.grid(column=3, row=0)

        self.botton_cinco = tk.Button(name="boton5", text="5")
        self.botton_cinco.grid(column=4, row=0)

        self.lable_uno = tk.Label(text="0")
        self.lable_uno.grid(column=4, row=1)
        self.ventana.mainloop()

    def funcion_boton_uno(self):
        self.botton_uno_value = 1
        self.funcion_Calcular_lable()

    def funcion_Calcular_lable(self):
        self.lable_uno.config(text=f"{self.botton_uno_value+}")


aplicacion = Aplicacion()
