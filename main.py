# IMPORTANTE: Ahora el import coincide con tu archivo inventario.py
from modelos.producto import Producto
from servicios.inventario import GestionInventario


def menu():
    print("\n*** MI TIENDITA - SISTEMA DE INVENTARIO ***")
    print("1. Registrar Producto")
    print("2. Eliminar Producto")
    print("3. Actualizar Datos")
    print("4. Buscar por Nombre")
    print("5. Ver Inventario")
    print("6. Salir")
    return input("¿Qué quieres hacer?: ")


def ejecucion():
    # Creamos el objeto que maneja la lógica
    logica = GestionInventario()

    while True:
        opcion = menu()

        if opcion == "1":
            try:
                id_p = int(input("ID (número): "))
                nom = input("Nombre: ")
                cant = int(input("Cantidad: "))
                pre = float(input("Precio: "))

                # Creamos el objeto Producto y lo mandamos al gestor
                nuevo = Producto(id_p, nom, cant, pre)
                logica.agregar(nuevo)
            except ValueError:
                print("Error: Pon números válidos en ID, Stock y Precio.")

        elif opcion == "2":
            try:
                borrar_id = int(input("ID del producto a borrar: "))
                logica.borrar(borrar_id)
            except ValueError:
                print("ID debe ser un número.")

        elif opcion == "3":
            try:
                id_up = int(input("ID a actualizar: "))
                n_cant = int(input("Nueva cantidad: "))
                n_pre = float(input("Nuevo precio: "))
                logica.actualizar(id_up, n_cant, n_pre)
            except ValueError:
                print("Error en los datos ingresados.")

        elif opcion == "4":
            nombre_b = input("Nombre a buscar: ")
            resultados = logica.buscar(nombre_b)
            if resultados:
                for r in resultados:
                    print(r.mostrar_info())
            else:
                print("No hay coincidencias.")

        elif opcion == "5":
            logica.ver_todo()

        elif opcion == "6":
            print("Cerrando el programa...")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    ejecucion()