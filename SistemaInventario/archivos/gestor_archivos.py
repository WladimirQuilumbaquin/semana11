import json
import os

RUTA_ARCHIVO = "datos/inventario.json"

def guardar_inventario(inventario):
    """Serializa el inventario y lo guarda en un archivo JSON."""
    os.makedirs("datos", exist_ok=True)
    datos = [p.to_dict() for p in inventario.get_productos_dict().values()]
    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)
    print("💾 Inventario guardado.")

def cargar_inventario(inventario):
    """Carga el inventario desde el archivo JSON."""
    if os.path.exists(RUTA_ARCHIVO):
        with open(RUTA_ARCHIVO, "r", encoding="utf-8") as f:
            datos = json.load(f)
        inventario.cargar_desde_lista(datos)
        print("📂 Inventario cargado desde archivo.")
    else:
        print("ℹ️ No hay archivo previo. Inventario vacío.")