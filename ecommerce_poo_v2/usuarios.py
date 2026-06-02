class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Admin(Usuario):
    def menu(self):
        return "\n--- ADMIN ---\n1. Listar Productos\n2. Crear Producto\n3. Guardar Catálogo\n6. Salir"

class Cliente(Usuario):
    def menu(self):
        return "\n--- CLIENTE ---\n1. Ver Catálogo\n2. Buscar Productos\n3. Agregar al Carrito\n4. Ver Carrito y Total\n5. Confirmar Compra\n6. Salir"
