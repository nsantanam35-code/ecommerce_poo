import datetime
from modelos import Producto, Catalogo, Carrito
from usuarios import Admin, Cliente
from excepciones import ProductoNoEncontradoError, CantidadInvalidaError

def main():
    catalogo = Catalogo()
    catalogo.cargar_desde_archivo()
    
    rol = input("Ingrese rol (admin/cliente): ").lower()
    usuario = Admin("Admin") if rol == "admin" else Cliente("Cliente")
    carrito = Carrito()

    while True:
        print(usuario.menu())
        opcion = input("Seleccione opción: ")
        
        try:
            if opcion == "6": 
                print("Saliendo...")
                break
                
            if isinstance(usuario, Admin):
                if opcion == "1":
                    print("\n--- CATÁLOGO ---")
                    for p in catalogo.productos.values(): print(p)
                elif opcion == "2":
                    pid = input("ID: ")
                    nom = input("Nombre: ")
                    cat = input("Categoría: ")
                    pre = input("Precio: ")
                    catalogo.agregar(Producto(pid, nom, cat, pre))
                elif opcion == "3":
                    catalogo.guardar_en_archivo()
                    print("Catálogo guardado.")
            
            elif isinstance(usuario, Cliente):
                if opcion == "1":
                    for p in catalogo.productos.values(): print(p)
                elif opcion == "2":
                    busqueda = input("Nombre o categoría a buscar: ").lower()
                    encontrados = [p for p in catalogo.productos.values() if busqueda in p.nombre.lower() or busqueda in p.categoria.lower()]
                    for p in encontrados: print(p)
                elif opcion == "3":
                    pid = input("ID producto: ")
                    if pid not in catalogo.productos: raise ProductoNoEncontradoError("ID no existe.")
                    cant = int(input("Cantidad: "))
                    if cant <= 0: raise CantidadInvalidaError("Cantidad debe ser mayor a 0")
                    carrito.agregar(catalogo.productos[pid], cant)
                elif opcion == "4":
                    for item in carrito.items:
                        p = item['producto']
                        print(f"{p.nombre} x {item['cantidad']} - ${p.precio * item['cantidad']}")
                    print(f"Total a pagar: ${carrito.calcular_total()}")
                elif opcion == "5":
                    if not carrito.items: print("Carrito vacío"); continue
                    with open("ordenes.txt", "a") as f:
                        f.write(f"{datetime.datetime.now()} | Total: ${carrito.calcular_total()}\n")
                    carrito.items = []
                    print("Compra confirmada y registrada.")
                
        except (ProductoNoEncontradoError, CantidadInvalidaError, ValueError) as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Error inesperado: {e}")

if __name__ == "__main__":
    main()
