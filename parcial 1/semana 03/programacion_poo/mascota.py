class Mascota:
    """Representa una mascota con sus datos y comportamientos básicos."""

    def __init__(self, nombre, especie, edad):
        # Los atributos guardan la información propia de cada mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Imprime los datos de esta mascota."""
        print("\n--- Información de la mascota ---")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        """Muestra un sonido de ejemplo según la especie."""
        sonidos = {
            "perro": "guau",
            "gato": "miau",
            "vaca": "muuu",
        }
        sonido = sonidos.get(self.especie.strip().lower(), "hace un sonido")
        print(f"{self.nombre} ({self.especie}) dice: {sonido}.")
