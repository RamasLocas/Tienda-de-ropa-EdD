# 1. ÁRBOL GENERAL (Categorías y Subcategorías)
class NodoCategoria:
    def __init__(self, nombre):
        self.nombre = nombre
        self.subcategorias = []  # Hijos: otros NodoCategoria
        self.elementos = []      # Hojas/contenido: objetos Prenda

    def agregar_subcategoria(self, nodo):
        self.subcategorias.append(nodo)

    def agregar_prenda(self, prenda):
        self.elementos.append(prenda)

    def contar_prendas(self):
        """Cuenta recursivamente las prendas propias más las de todas sus subcategorías."""
        total = len(self.elementos)
        for sub in self.subcategorias:
            total += sub.contar_prendas()
        return total

    def mostrar(self, nivel=0):
        sangria = "  " * nivel
        total_rama = self.contar_prendas()
        print(f"{sangria}- {self.nombre} ({total_rama} prendas)")
        for prenda in self.elementos:
            print(f"{sangria}    * {prenda}")
        for sub in self.subcategorias:
            sub.mostrar(nivel + 1)


# 2. ÁRBOL BINARIO DE BÚSQUEDA (BST por Código)
class NodoBST:
    def __init__(self, clave, elemento):
        self.clave = clave          # Ej: prenda.codigo
        self.elemento = elemento    # El objeto Prenda completo
        self.izquierda = None
        self.derecha = None

    def insertar(self, clave, elemento):
        if clave < self.clave:
            if self.izquierda is None:
                self.izquierda = NodoBST(clave, elemento)
            else:
                self.izquierda.insertar(clave, elemento)
        elif clave > self.clave:
            if self.derecha is None:
                self.derecha = NodoBST(clave, elemento)
            else:
                self.derecha.insertar(clave, elemento)
        else:
            # Si la clave ya existe, actualizamos la referencia al elemento
            self.elemento = elemento

    def buscar(self, clave, comparaciones=0):
        comparaciones += 1
        if clave == self.clave:
            return self.elemento, comparaciones
        elif clave < self.clave and self.izquierda is not None:
            return self.izquierda.buscar(clave, comparaciones)
        elif clave > self.clave and self.derecha is not None:
            return self.derecha.buscar(clave, comparaciones)
        return None, comparaciones


def recorrido_inorden(nodo, resultado=None):
    """Recorre Izquierda -> Nodo -> Derecha para devolver todo ordenado por clave."""
    if resultado is None:
        resultado = []
    if nodo is not None:
        recorrido_inorden(nodo.izquierda, resultado)
        resultado.append(nodo.elemento)
        recorrido_inorden(nodo.derecha, resultado)
    return resultado

# 2. FUNCIONES AUXILIARES PARA MANTENER LOS ÁRBOLES SINCRONIZADOS
def eliminar_de_categoria(nodo_cat, codigo):
    for p in nodo_cat.elementos:
        if p.codigo == codigo:
            nodo_cat.elementos.remove(p)
            return True
    for sub in nodo_cat.subcategorias:
        if eliminar_de_categoria(sub, codigo):
            return True
    return False

def reconstruir_bst(lista):
    """Reconstruye el BST tomando el punto medio para mantenerlo balanceado."""
    if not lista:
        return None
    ordenada = sorted(lista, key=lambda p: p.codigo)
    def construir_balanceado(sublista):
        if not sublista:
            return None
        medio = len(sublista) // 2
        nodo = NodoBST(sublista[medio].codigo, sublista[medio])
        nodo.izquierda = construir_balanceado(sublista[:medio])
        nodo.derecha = construir_balanceado(sublista[medio + 1:])
        return nodo
    return construir_balanceado(ordenada)