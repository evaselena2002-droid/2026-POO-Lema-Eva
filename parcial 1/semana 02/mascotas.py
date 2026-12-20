class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print(
            f"Hola, soy {self.nombre}, soy un(a) {self.especie} "
            f"y tengo {self.edad} años."
        )

    def cumplir_anios(self):
        self.edad += 1
        print(f"¡Feliz cumpleaños, {self.nombre}! Ahora tiene {self.edad} años.")


if __name__ == "__main__":
    mascota_1 = Mascota("Luna", "perro", 3)
    mascota_2 = Mascota("Milo", "gato", 2)

    mascota_1.presentarse()
    mascota_1.cumplir_anios()

    mascota_2.presentarse()
    mascota_2.cumplir_anios()
