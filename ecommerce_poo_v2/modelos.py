from excepciones import ProductoNoEncontradoError

class Producto:
    def __init__(self, id_prod, nombre, categoria, precio):
        self.id_prod = id_prod
        self.nombre = nombre
        self.categoria = categoria
        self.precio = float(precio)

    def __str__(self):
        return f"[{self.id_prod}] {self.nombre} - {self.categoria} (${self.precio})"

class Catalogo:
    def __init__(self):
        self.productos = {}

    def agregar(self, producto):
        self.productos[producto.id_prod] = producto

    def cargar_desde_archivo(self, archivo="catalogo.txt"):
        try:
            with open(archivo, "r") as f:
                for linea in f:
                    datos = linea.strip().split("|")
                    if len(datos) == 4:
                        p = Producto(datos[0], datos[1], datos[2], float(datos[3]))
                        self.agregar(p)
        except FileNotFoundError:
            print("Nota: No se encontró catálogo previo, iniciando sistema vacío.")

    def guardar_en_archivo(self, archivo="catalogo.txt"):
        with open(archivo, "w") as f:
            for p in self.productos.values():
                f.write(f"{p.id_prod}|{p.nombre}|{p.categoria}|{p.precio}\n")

class Carrito:
    def __init__(self):
        self.items = []

    def agregar(self, producto, cantidad):
        self.items.append({'producto': producto, 'cantidad': cantidad})

    def calcular_total(self):
        return sum(item['producto'].precio * item['cantidad'] for item in self.items)
