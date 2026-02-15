from modelos.producto import Producto

class GestionInventario:
    def __init__(self):
        # Nuestra "base de datos" es esta lista de objetos
        self.lista_productos = []

    def agregar(self, p):
        # Checamos que no se repita el ID
        for item in self.lista_productos:
            if item.get_id() == p.get_id():
                print("Ese ID ya lo usaste, intenta con otro.")
                return
        self.lista_productos.append(p)
        print("Listo, producto guardado.")

    def borrar(self, id_a_borrar):
        for item in self.lista_productos:
            if item.get_id() == id_a_borrar:
                self.lista_productos.remove(item)
                print("Producto eliminado con éxito.")
                return
        print("No encontré ese ID.")

    def actualizar(self, id_p, nueva_c, nuevo_p):
        for item in self.lista_productos:
            if item.get_id() == id_p:
                item.set_cantidad(nueva_c)
                item.set_precio(nuevo_p)
                print("Datos actualizados correctamente.")
                return
        print("No se pudo actualizar, ID no existe.")

    def buscar(self, nombre_p):
        encontrados = []
        for item in self.lista_productos:
            if nombre_p.lower() in item.get_nombre().lower():
                encontrados.append(item)
        return encontrados

    def ver_todo(self):
        if len(self.lista_productos) == 0:
            print("El inventario está vacío.")
        else:
            print("\n--- PRODUCTOS EN TIENDA ---")
            for item in self.lista_productos:
                print(item.mostrar_info())