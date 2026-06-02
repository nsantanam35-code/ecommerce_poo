Este proyecto es una aplicación de comercio electrónico desarrollada en **Python** utilizando los principios de **Programación Orientada a Objetos (POO)**. El sistema permite la gestión de productos por parte de un administrador y la realización de compras por parte de clientes a través de la terminal.

## Características Técnicas
- **Programación Orientada a Objetos:** Uso de clases, composición y herencia.
- **Herencia:** Roles de `Admin` y `Cliente` extendidos desde una clase base `Usuario`.
- **Manejo de Errores:** Implementación de excepciones personalizadas (`ProductoNoEncontradoError`, `CantidadInvalidaError`).
- **Persistencia de Datos:** Lectura y escritura en archivos de texto (`catalogo.txt` para productos y `ordenes.txt` para el historial de ventas).

## Requisitos
- Tener instalado Python 3.x.

## Estructura del Proyecto
- `main.py`: Punto de entrada y gestión del menú principal.
- `modelos.py`: Contiene las clases `Producto`, `Catalogo` y `Carrito`.
- `usuarios.py`: Define los roles de usuario (`Admin` y `Cliente`).
- `excepciones.py`: Define las excepciones personalizadas del sistema.

## Cómo ejecutar
1. Abre una terminal en la carpeta del proyecto.
2. Ejecuta el programa con:
   ```bash
   python main.py