# Tarea Semana 3: Programación Tradicional y POO

**Estudiante:** Eva Lema

## Descripción

Este proyecto resuelve el registro y la presentación de información de mascotas
de dos maneras. Ambos programas solicitan el nombre, la especie y la edad de
dos mascotas y muestran sus datos.

- `programacion_tradicional/tradicional.py` usa variables y funciones, sin
  definir clases.
- `programacion_poo/mascota.py` define la clase `Mascota`, sus atributos y los
  métodos `mostrar_informacion()` y `hacer_sonido()`.
- `programacion_poo/main.py` solicita los datos, crea dos objetos `Mascota` y
  ejecuta sus métodos.

## Cómo ejecutar

Desde esta carpeta, ejecute uno de estos comandos en una terminal:

```text
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

La edad debe ingresarse como un número entero.

## Reflexión

En la programación tradicional, los datos se reciben en variables y se pasan
como argumentos a las funciones que los procesan. En la programación orientada
a objetos, cada instancia de `Mascota` reúne sus datos (atributos) y las
acciones que puede realizar (métodos). Para este ejemplo pequeño, ambos
enfoques resuelven el mismo problema; la POO facilita mantener organizada la
información y el comportamiento de cada mascota cuando el programa crece.
