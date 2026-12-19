# Confeccionar una clase que administre una agenda personal. Se debe almacenar el nombre de la persona, teléfono y mail
# Debe mostrar un menú con las siguientes opciones:
# 1- Carga de un contacto en la agenda.
# 2- Listado completo de la agenda.
# 3- Consulta ingresando el nombre de la persona.
# 4- Modificación de su teléfono y mail.
# 5- Finalizar programa.

class Agenda:
    def __init__(self):
        self.nombres = []
        self.telefono = []
        self.email = []
        pass

    def menu(self):
        opcion = 0
        while opcion != 5:
            print("1 - Cargar contacto")
            print("2 - Listado completo")
            print("3 - Busqueda cita")
            print("4 - Modificar telefono y mail")
            print("5 - Finalizar programa")
            opcion = int(input("Introduzca la opcion: "))
            if opcion == 1:
                self.cargar_contacto()
            elif opcion == 2:
                self.enseñar_listado()
            elif opcion == 3:
                self.busqueda_cita()
            elif opcion == 4:
                self.modificacion()

    def cargar_contacto(self):
        while True:
            nombre = input(
                "Introduzca el nombre del contacto (exit para salir): ")
            if nombre == "exit":
                break
            self.nombres.append(nombre)
            telefono = input("Introduzca el telefono del contacto: ")
            self.telefono.append(telefono)
            email = input("Introduzca el email del contacto: ")
            self.email.append(email)

    def enseñar_listado(self):
        for agendado in range(len(self.nombres)):
            print(self.nombres[agendado])
            print(self.telefono[agendado])
            print(self.email[agendado])

    def busqueda_cita(self):
        nombre_cita = input("Introduzca el nombre de cita que quiere buscar: ")
        for nombre in range(len(self.nombres)):
            if nombre_cita == self.nombres[nombre]:
                print(self.nombres[nombre])
                print(self.telefono[nombre])
                print(self.email[nombre])

    def modificacion(self):
        nombre_cita = input("Introduzca el contacto que quiere modificar: ")
        for nombre in range(len(self.nombres)):
            if nombre_cita == self.nombres[nombre]:
                nuevo_email = input("Introduzca el nuevo email del contacto")
                nuevo_telefono = int(
                    input("Introduzca el nuevo telefono del contacto: "))
                self.email[nombre] = nuevo_email
                self.telefono[nombre] = nuevo_telefono
        pass


agenda = Agenda()
agenda.menu()
