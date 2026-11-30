from modelos import Prenda
from estructuras import NodoCategoria, NodoBST, recorrido_inorden, reconstruir_bst, eliminar_de_categoria
from persistencia import guardar_catalogo, cargar_catalogo

    # --- CELDA 3: ESTRUCTURAS PRINCIPALES Y CARGA DE 30 PRENDAS ---

# 1. Jerarquia del Arbol General (Categorias)
raiz_tienda = NodoCategoria("Tienda de Ropa")
cat_indumentaria = NodoCategoria("Indumentaria")
cat_invierno = NodoCategoria("Invierno")
sub_camperas = NodoCategoria("Camperas")
sub_buzos = NodoCategoria("Buzos")
cat_verano = NodoCategoria("Verano")
sub_remeras = NodoCategoria("Remeras")
sub_shorts = NodoCategoria("Shorts")
cat_calzado = NodoCategoria("Calzado")
sub_zapatillas = NodoCategoria("Zapatillas")
sub_botas = NodoCategoria("Botas")

# Conectamos las ramas
raiz_tienda.agregar_subcategoria(cat_indumentaria)
raiz_tienda.agregar_subcategoria(cat_calzado)

cat_indumentaria.agregar_subcategoria(cat_invierno)
cat_indumentaria.agregar_subcategoria(cat_verano)

cat_invierno.agregar_subcategoria(sub_camperas)
cat_invierno.agregar_subcategoria(sub_buzos)

cat_verano.agregar_subcategoria(sub_remeras)
cat_verano.agregar_subcategoria(sub_shorts)

cat_calzado.agregar_subcategoria(sub_zapatillas)
cat_calzado.agregar_subcategoria(sub_botas)

# 2. Datos iniciales: 30 prendas asociadas a su nodo de categoria
datos_iniciales = [
    # Camperas (5)
    (Prenda("P015", "Campera Puffer Termica", "L", "Negro", 85000, 6), sub_camperas),
    (Prenda("P003", "Campera Jean Clasica", "M", "Azul", 62000, 10), sub_camperas),
    (Prenda("P022", "Campera Rompevientos", "XL", "Verde", 54000, 8), sub_camperas),
    (Prenda("P008", "Campera Ecocuero", "S", "Negro", 92000, 4), sub_camperas),
    (Prenda("P027", "Parka Gabardina", "L", "Beige", 98000, 3), sub_camperas),
    # Buzos (5)
    (Prenda("P011", "Buzo Hoodie Oversize", "L", "Gris", 42000, 15), sub_buzos),
    (Prenda("P025", "Buzo Canguro Friza", "M", "Bordó", 39500, 12), sub_buzos),
    (Prenda("P001", "Buzo Cuello Redondo", "S", "Blanco", 35000, 9), sub_buzos),
    (Prenda("P019", "Buzo Medio Cierre", "XL", "Azul", 46000, 7), sub_buzos),
    (Prenda("P030", "Buzo Estampado Urbano", "M", "Negro", 44000, 11), sub_buzos),
    # Remeras (6)
    (Prenda("P006", "Remera Basica Algodon", "M", "Blanco", 18000, 25), sub_remeras),
    (Prenda("P018", "Remera Basica Algodon", "L", "Negro", 18000, 20), sub_remeras),
    (Prenda("P012", "Remera Oversize Boxy", "L", "Beige", 24000, 14), sub_remeras),
    (Prenda("P028", "Remera Estampada Rock", "S", "Gris", 22500, 8), sub_remeras),
    (Prenda("P004", "Chomba Pique Clasica", "XL", "Azul", 29000, 10), sub_remeras),
    (Prenda("P021", "Musculosa Deportiva", "M", "Negro", 16500, 18), sub_remeras),
    # Shorts (4)
    (Prenda("P009", "Short Cargo Gabardina", "M", "Verde", 32000, 9), sub_shorts),
    (Prenda("P024", "Bermuda Jean Gastado", "L", "Celeste", 36000, 7), sub_shorts),
    (Prenda("P014", "Short Rustico Algodon", "S", "Gris", 21000, 16), sub_shorts),
    (Prenda("P029", "Short Banio Secado Rapido", "XL", "Rojo", 23000, 12), sub_shorts),
    # Zapatillas (6)
    (Prenda("P007", "Zapatillas Urbanas Lona", "41", "Blanco", 68000, 8), sub_zapatillas),
    (Prenda("P016", "Zapatillas Running Air", "42", "Negro", 115000, 5), sub_zapatillas),
    (Prenda("P002", "Zapatillas Skate Gamuza", "40", "Gris", 79000, 6), sub_zapatillas),
    (Prenda("P023", "Zapatillas Botita Retro", "43", "Rojo", 89000, 4), sub_zapatillas),
    (Prenda("P010", "Zapatillas Training", "39", "Azul", 74000, 9), sub_zapatillas),
    (Prenda("P026", "Zapatillas Cuero Minimal", "42", "Blanco", 95000, 5), sub_zapatillas),
    # Botas (4)
    (Prenda("P005", "Borcegos Cuero Cania Alta", "41", "Negro", 125000, 4), sub_botas),
    (Prenda("P017", "Botines Chelsea Gamuza", "42", "Marron", 110000, 3), sub_botas),
    (Prenda("P013", "Botas Trekking Impermeables", "43", "Verde", 138000, 5), sub_botas),
    (Prenda("P020", "Borcegos Plataforma", "38", "Negro", 118000, 6), sub_botas),
]

###### NUEVO CODIGO ######

# 3. Poblamos Lista, Arbol de Categorias y BST simultaneamente
catalogo = []
arbol_bst = None

# Diccionario para ubicar cada rama del arbol por su nombre al leer el JSON
nodos_por_nombre = {
    "Camperas": sub_camperas,
    "Buzos": sub_buzos,
    "Remeras": sub_remeras,
    "Shorts": sub_shorts,
    "Zapatillas": sub_zapatillas,
    "Botas": sub_botas,
}

# Al arrancar el programa, revisamos si ya existe un JSON guardado
datos_guardados = cargar_catalogo()

if datos_guardados is not None:
    print("Cargando catalogo desde datos/catalogo.json...")
    for prenda, nombre_cat in datos_guardados:
        catalogo.append(prenda)
        nodos_por_nombre[nombre_cat].agregar_prenda(prenda)
    arbol_bst = reconstruir_bst(catalogo)
else:
    print("Primera ejecucion: cargando 30 prendas por defecto...")
    for prenda, nodo_cat in datos_iniciales:
        catalogo.append(prenda)
        nodo_cat.agregar_prenda(prenda)
        if arbol_bst is None:
            arbol_bst = NodoBST(prenda.codigo, prenda)
        else:
            arbol_bst.insertar(prenda.codigo, prenda)
    guardar_catalogo(raiz_tienda)  # Crea el JSON automaticamente la primera vez

print(f"Catalogo listo con {len(catalogo)} prendas.")


# --- FUNCIONES DE BUSQUEDA Y CONSULTA ---
def buscar_secuencial_codigo(lista, codigo):
    codigo = codigo.upper().strip()
    comparaciones = 0
    for prenda in lista:
        comparaciones += 1
        if prenda.codigo == codigo:
            return prenda, comparaciones
    return None, comparaciones


def buscar_secuencial_criterio(lista, texto):
    texto = texto.lower().strip()
    resultados = []
    comparaciones = 0
    for prenda in lista:
        comparaciones += 1
        if texto in prenda.nombre.lower() or texto == prenda.talle.lower():
            resultados.append(prenda)
    return resultados, comparaciones


def consultar_talles_disponibles(lista, nombre_buscado):
    nombre_buscado = nombre_buscado.lower().strip()
    encontrados = [p for p in lista if nombre_buscado in p.nombre.lower()]
    if not encontrados:
        print("No se encontraron prendas con ese nombre.")
        return
    print(f"\nDisponibilidad para '{nombre_buscado}':")
    for p in encontrados:
        estado = f"{p.stock} unid." if p.stock > 0 else "SIN STOCK"
        print(f"  - [{p.codigo}] {p.nombre} ({p.color}) -> Talle {p.talle}: {estado}")


# --- MENU PRINCIPAL ---
def ejecutar_menu():
    global arbol_bst
    mapa_categorias = {
        "1": ("Camperas", sub_camperas),
        "2": ("Buzos", sub_buzos),
        "3": ("Remeras", sub_remeras),
        "4": ("Shorts", sub_shorts),
        "5": ("Zapatillas", sub_zapatillas),
        "6": ("Botas", sub_botas),
    }

    while True:
        print("\n" + "=" * 45)
        print("      TIENDA DE ROPA - MENU PRINCIPAL")
        print("=" * 45)
        print("1. Buscar prenda por codigo (Lista vs. Arbol BST)")
        print("2. Buscar prenda por nombre o talle (Secuencial)")
        print("3. Explorar catalogo por categorias (Arbol General)")
        print("4. Listar todo ordenado por codigo (Inorden BST)")
        print("5. Agregar nueva prenda")
        print("6. Modificar precio o stock de una prenda")
        print("7. Eliminar prenda")
        print("8. Ver talles disponibles de un modelo")
        print("0. Salir")
        print("=" * 45)

        opcion = input("Opcion: ").strip()

        if opcion == "1":
            cod = input("Ingresa el codigo (ej. P015, P030): ").strip().upper()
            res_lista, comp_lista = buscar_secuencial_codigo(catalogo, cod)
            res_bst, comp_bst = arbol_bst.buscar(cod) if arbol_bst else (None, 0)

            print("\n--- RESULTADO DE BUSQUEDA ---")
            if res_bst:
                print(f"Encontrada: {res_bst}")
            else:
                print(f"No existe ninguna prenda con código '{cod}'.")
            print(f"Comparaciones en Lista (secuencial): {comp_lista}")
            print(f"Comparaciones en Arbol BST:          {comp_bst}")

        elif opcion == "2":
            criterio = input("Ingresa nombre (ej. Buzo) o talle (ej. L, 42): ")
            resultados, comp = buscar_secuencial_criterio(catalogo, criterio)
            print(f"\nSe encontraron {len(resultados)} coincidencias ({comp} comparaciones):")
            for p in resultados:
                print(f"  * {p}")

        elif opcion == "3":
            print("\n--- ARBOL DE CATEGORIAS ---")
            raiz_tienda.mostrar()

        elif opcion == "4":
            print("\n--- CATALOGO ORDENADO (RECORRIDO INORDEN) ---")
            ordenadas = recorrido_inorden(arbol_bst)
            for p in ordenadas:
                print(f"  * {p}")

        elif opcion == "5":
            try:
                cod = input("Codigo nuevo (ej. P031): ").upper().strip()
                if buscar_secuencial_codigo(catalogo, cod)[0] is not None:
                    print("Error: Ese codigo ya existe en el catalogo.")
                    continue
                nom = input("Nombre: ")
                talle = input("Talle: ")
                color = input("Color: ")
                precio = float(input("Precio: "))
                stock = int(input("Stock: "))

                print("Categoria: 1.Camperas | 2.Buzos | 3.Remeras | 4.Shorts | 5.Zapatillas | 6.Botas")
                cat_op = input("Elegi categoria (1-6): ").strip()
                if cat_op not in mapa_categorias:
                    print("Categoria invalida.")
                    continue

                nueva = Prenda(cod, nom, talle, color, precio, stock)
                catalogo.append(nueva)
                mapa_categorias[cat_op][1].agregar_prenda(nueva)
                if arbol_bst is None:
                    arbol_bst = NodoBST(nueva.codigo, nueva)
                else:
                    arbol_bst.insertar(nueva.codigo, nueva)

                guardar_catalogo(raiz_tienda)  # <-- Guarda el cambio en el JSON
                print(f"Prenda agregada y guardada en JSON: {nueva}")
            except ValueError as e:
                print(f"Dato invalido: {e}")

        elif opcion == "6":
            cod = input("Codigo de la prenda a modificar: ").upper().strip()
            prenda, _ = arbol_bst.buscar(cod) if arbol_bst else (None, 0)
            if not prenda:
                print("Prenda no encontrada.")
                continue
            print(f"Actual: {prenda}")
            try:
                nuevo_precio = input("Nuevo precio (Enter para mantener): ").strip()
                nuevo_stock = input("Nuevo stock (Enter para mantener): ").strip()
                if nuevo_precio:
                    prenda.precio = float(nuevo_precio)
                if nuevo_stock:
                    prenda.stock = int(nuevo_stock)

                guardar_catalogo(raiz_tienda)  # <-- Guarda el cambio en el JSON
                print(f"Actualizada y guardada en JSON: {prenda}")
            except ValueError as e:
                print(f"Error al actualizar: {e}")

        elif opcion == "7":
            cod = input("Codigo de la prenda a eliminar: ").upper().strip()
            prenda, _ = buscar_secuencial_codigo(catalogo, cod)
            if not prenda:
                print("Prenda no encontrada.")
                continue
            catalogo.remove(prenda)
            eliminar_de_categoria(raiz_tienda, cod)
            arbol_bst = reconstruir_bst(catalogo)

            guardar_catalogo(raiz_tienda)  # <-- Guarda el cambio en el JSON
            print(f"Prenda [{cod}] eliminada y JSON actualizado.")

        elif opcion == "8":
            modelo = input("Ingresa el nombre del modelo (ej. Remera Basica): ")
            consultar_talles_disponibles(catalogo, modelo)

        elif opcion == "0":
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    ejecutar_menu()