class Cliente:
    """Representa a un cliente y la mesa que ocupa."""

    def __init__(self, nombre, numero_mesa):
        self.nombre = nombre
        self.numero_mesa = numero_mesa

    def __str__(self):
        return f"{self.nombre} - mesa {self.numero_mesa}"
