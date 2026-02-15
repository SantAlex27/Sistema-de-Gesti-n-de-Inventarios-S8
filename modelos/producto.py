class Producto:
    # --- POO: CONSTRUCTOR ---
    # Aquí definimos qué datos necesita cada producto para existir
    def __init__(self, id, nombre, cantidad, precio):
        self.id = id
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    # --- POO: GETTERS ---
    # Sirven para leer los datos de forma ordenada
    def get_id(self):
        return self.id

    def get_nombre(self):
        return self.nombre

    def get_cantidad(self):
        return self.cantidad

    def get_precio(self):
        return self.precio

    # --- POO: SETTERS ---
    # Sirven para cambiar los datos (ej: cuando llega más stock)
    def set_cantidad(self, nueva_cantidad):
        self.cantidad = nueva_cantidad

    def set_precio(self, nuevo_precio):
        self.precio = nuevo_precio

    def mostrar_info(self):
        # Un método sencillo para imprimir los datos bonitos
        return f"ID: {self.id} | Prod: {self.nombre} | Stock: {self.cantidad} | Precio: ${self.precio}"