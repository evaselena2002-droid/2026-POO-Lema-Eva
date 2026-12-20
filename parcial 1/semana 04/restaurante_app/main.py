from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


if __name__ == "__main__":
    # Se crea el restaurante y algunos objetos para demostrar el sistema.
    restaurante = Restaurante("Sabores de Casa")

    producto_1 = Producto("Locro de papa", "Plato", 4.50)
    producto_2 = Producto("Jugo de naranjilla", "Bebida", 1.75)
    cliente_1 = Cliente("Ana Pérez", 1)
    cliente_2 = Cliente("Luis Gómez", 2)

    # El servicio principal registra los productos y clientes.
    restaurante.agregar_producto(producto_1)
    restaurante.agregar_producto(producto_2)
    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    restaurante.mostrar_informacion()
