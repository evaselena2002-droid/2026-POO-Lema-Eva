# Tarea Semana 4: Sistema modular de restaurante

**Estudiante:** Eva Lema

## Descripción

Este proyecto demuestra la organización modular de un sistema sencillo de
restaurante. Permite registrar productos y clientes en un objeto `Restaurante`
y mostrar la información en consola. Los productos y clientes se representan
con sus propias clases, y `__str__()` define cómo se muestran como texto.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
```

- `modelos/producto.py`: define la clase `Producto` y sus datos.
- `modelos/cliente.py`: define la clase `Cliente` y sus datos.
- `servicios/restaurante.py`: define `Restaurante`, que administra los
  productos y clientes.
- `main.py`: crea los objetos, los registra y muestra el resultado.

## Ejecución

Desde la carpeta `semana 04`, ejecute:

```text
python restaurante_app/main.py
```

## Reflexión

La modularización separa cada responsabilidad en archivos claros. Así, los
modelos describen los datos del dominio y el servicio administra las
operaciones, lo que facilita comprender, mantener y ampliar el programa.
