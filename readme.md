#  Sistema de Gestión de Inventarios (POO) SEMANA 8

Buen día esta es mi tarea de Gestión de Inventarios desarrollado en Python. El objetivo es administrar los productos de una tienda aplicando los fundamentos de la **Programación Orientada a Objetos (POO)**.

##  Características
El sistema permite realizar las siguientes acciones a través de una consola interactiva:
* **Registrar:** Añadir nuevos productos con un ID único.
* **Eliminar:** Quitar productos del sistema usando su ID.
* **Actualizar:** Modificar el stock o el precio de productos ya existentes.
* **Buscar:** Localizar productos por coincidencia de nombre.
* **Listado:** Ver todos los productos guardados en el inventario.

##  Estructura del Proyecto
El código está organizado de forma modular para separar las responsabilidades:

* `modelos/`: Contiene la clase `Producto` (la entidad del sistema).
* `servicios/`: Contiene la clase `GestionInventario` (la lógica del negocio).
* `main.py`: Es el punto de entrada y contiene el menú interactivo.

##  Conceptos de POO Aplicados
En este código puse en práctica:
1. **Clases y Objetos:** Estructuras personalizadas para representar productos.
2. **Encapsulamiento:** Uso de métodos *Getters* y *Setters* para manejar los datos de forma segura.
3. **Abstracción:** Simplificación de los atributos de un producto real a datos esenciales para el sistema.
4. **Modularización:** División del código en archivos separados para un mejor mantenimiento.

##  Cómo ejecutarlo
1. Tener instalado Python 3.x.
2. Clonar o descargar este repositorio.
3. Abrir la terminal en la carpeta del proyecto.
4. Ejecutar el comando:
   ```bash
   python main.py