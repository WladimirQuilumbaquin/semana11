class Producto:
    """Clase que representa un producto del inventario."""

    def __init__(self, id: int, nombre: str, cantidad: int, precio: float):
        self.__id = id
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__precio = precio

    # Getters
    def get_id(self):
        return self.__id

    def get_nombre(self):
        return self.__nombre

    def get_cantidad(self):
        return self.__cantidad

    def get_precio(self):
        return self.__precio

    # Setters
    def set_cantidad(self, cantidad: int):
        self.__cantidad = cantidad

    def set_precio(self, precio: float):
        self.__precio = precio

    # Convertir a diccionario (para guardar en archivo)
    def to_dict(self):
        return {
            "id": self.__id,
            "nombre": self.__nombre,
            "cantidad": self.__cantidad,
            "precio": self.__precio
        }

    def __str__(self):
        return f"[{self.__id}] {self.__nombre} | Cantidad: {self.__cantidad} | Precio: ${self.__precio:.2f}"