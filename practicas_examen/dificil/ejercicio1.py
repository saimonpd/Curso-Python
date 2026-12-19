productos = {
    "laptop": {"precio": 800, "stock": 5},
    "mouse": {"precio": 15, "stock": 20},
    "teclado": {"precio": 45, "stock": 12},
    "monitor": {"precio": 200, "stock": 8}
}
carrito = {}


class Tienda:
    def __init__(self):
        self.productos = productos
        self.carrito = carrito
        pass

    def menu(self):
        opcion = 0
        while opcion != 5:
            print("1 - Ver productos disponibles")
            print("2 - Añadir produccto al carrito")
            print("3 - Ver carrito")
            print("4 - Calcular total")
            print("5 - Salir")
            opcion = int(input("Introduzca la opcion: "))
            if opcion == 1:
                self.cargar_productos()
            if opcion == 2:
                self.añadir_producto()
            if opcion == 3:
                self.ver_carrito()
            if opcion == 4:
                self.calcular_total()

    def cargar_productos(self):
        print("== PRODUCTOS ==")
        print(productos)
        print("=============")

    def añadir_producto(self):
        producto = input(
            "Introduzca el producto que desea añadir al carrito: ").lower()
        if producto not in self.productos:
            print("Este producto no existe")
            return
        cantidad = int(input("Introduzca la cantidad que desea comprar: "))
        if cantidad > self.productos[producto]["stock"]:
            print("No hay suficientes productos")
            return
        if producto in self.carrito:
            self.carrito[producto] += cantidad
        else:
            self.carrito[producto] += cantidad
        print("Producto añadido correctamente.")

    def ver_carrito(self):
        print("== CARRITO ==")
        if not self.carrito:
            print("El carrito esta vacio")
            return
        for nombre, cantidad in self.carrito.items():
            print(f"{nombre}: {cantidad}")
        print("=============")

    def calcular_total(self):
        total = 0
        for producto, cantidad in self.carrito.items():
            total += self.productos[productos]["precios"] * cantidad
        print(f"Total a pagar: {total}€")


t = Tienda()
t.menu()
