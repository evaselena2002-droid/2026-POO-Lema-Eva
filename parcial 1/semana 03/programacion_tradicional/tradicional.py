def registrar_mascota(numero):
    """Solicita los datos de una mascota y los muestra de forma organizada."""
    print(f"\nRegistro de la mascota {numero}")
    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad en años: "))

    mostrar_informacion(nombre, especie, edad)


def mostrar_informacion(nombre, especie, edad):
    """Muestra los datos recibidos mediante variables."""
    print("\n--- Información de la mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")


if __name__ == "__main__":
    # Se registran dos mascotas usando funciones, sin definir clases.
    registrar_mascota(1)
    registrar_mascota(2)
