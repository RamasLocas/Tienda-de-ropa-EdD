import json
import os
from modelos import Prenda

RUTA_ARCHIVO = os.path.join("datos", "catalogo.json")

def guardar_catalogo(raiz_categorias):
    """Recorre el arbol de categorias y guarda todas las prendas con su rubro en JSON."""
    os.makedirs("datos", exist_ok=True)
    registros = []

    def recolectar(nodo):
        for prenda in nodo.elementos:
            item = prenda.to_dict()
            item["categoria"] = nodo.nombre  # Guardamos el nombre de la subcategoria
            registros.append(item)
        for sub in nodo.subcategorias:
            recolectar(sub)

    recolectar(raiz_categorias)

    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(registros, f, indent=4, ensure_ascii=False)

def cargar_catalogo():
    """Lee el JSON y devuelve una lista de tuplas (Prenda, nombre_categoria)."""
    if not os.path.exists(RUTA_ARCHIVO) or os.path.getsize(RUTA_ARCHIVO) == 0:
        return None

    try:
        with open(RUTA_ARCHIVO, "r", encoding="utf-8") as f:
            registros = json.load(f)
    except json.JSONDecodeError:
        return None

    if not registros:
        return None

    resultado = []
    for item in registros:
        prenda = Prenda.from_dict(item)
        resultado.append((prenda, item["categoria"]))
    return resultado