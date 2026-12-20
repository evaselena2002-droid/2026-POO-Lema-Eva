class Restaurante:
    """Administra los productos y clientes registrados."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_informacion(self):
        print(f"\n=== {self.nombre} ===")

        print("\nProductos disponibles:")
        if self.productos:
            for producto in self.productos:
                print(f"- {producto}")
        else:
            print("No hay productos registrados.")

        print("\nClientes registrados:")
        if self.clientes:
            for cliente in self.clientes:
                print(f"- {cliente}")
        else:
            print("No hay clientes registrados.")
