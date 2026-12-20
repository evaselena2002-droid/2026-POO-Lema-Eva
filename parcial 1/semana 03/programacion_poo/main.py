from mascota import Mascota


def solicitar_mascota(numero):
    """Solicita los datos y crea un objeto Mascota."""
    print(f"\nRegistro de la mascota {numero}")
    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad en años: "))
    return Mascota(nombre, especie, edad)


if __name__ == "__main__":
    # Se crean dos objetos distintos a partir de la clase Mascota.
    mascota_1 = solicitar_mascota(1)
    mascota_2 = solicitar_mascota(2)

    # Cada objeto utiliza los métodos definidos en la clase.
    for mascota in (mascota_1, mascota_2):
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
