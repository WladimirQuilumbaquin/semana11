from modelos.producto import Producto

class Inventario:
    """Clase que gestiona la colección de productos usando un diccionario."""

    def __init__(self):
        # Diccionario: {id: Producto}
        self.__productos = {}

    def añadir_producto(self, producto: Producto):
        if producto.get_id() in self.__productos:
            print("❌ Ya existe un producto con ese ID.")
        else:
            self.__productos[producto.get_id()] = producto
            print(f"✅ Producto '{producto.get_nombre()}' añadido.")

    def eliminar_producto(self, id: int):
        if id in self.__productos:
            nombre = self.__productos[id].get_nombre()
            del self.__productos[id]
            print(f"✅ Producto '{nombre}' eliminado.")
        else:
            print("❌ Producto no encontrado.")

    def actualizar_producto(self, id: int, nueva_cantidad=None, nuevo_precio=None):
        if id in self.__productos:
            if nueva_cantidad is not None:
                self.__productos[id].set_cantidad(nueva_cantidad)
            if nuevo_precio is not None:
                self.__productos[id].set_precio(nuevo_precio)
            print("✅ Producto actualizado.")
        else:
            print("❌ Producto no encontrado.")

    def buscar_por_nombre(self, nombre: str):
        # Uso de colección: lista de coincidencias
        resultados = [p for p in self.__productos.values() if nombre.lower() in p.get_nombre().lower()]
        if resultados:
            for p in resultados:
                print(p)
        else:
            print("❌ No se encontraron productos.")

    def mostrar_todos(self):
        if self.__productos:
            for p in self.__productos.values():
                print(p)
        else:
            print("📦 El inventario está vacío.")

    def get_productos_dict(self):
        return self.__productos

    def cargar_desde_lista(self, lista: list):
        """Carga productos desde una lista de diccionarios (leída desde archivo)."""
        for item in lista:
            p = Producto(item["id"], item["nombre"], item["cantidad"], item["precio"])
            self.__productos[p.get_id()] = p