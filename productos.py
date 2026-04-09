"""
Módulo de productos - Gestiona el catálogo de la tienda
"""

# Catálogo de productos como lista de diccionarios
catalogo = [
    {"id": 1, "nombre": "Camiseta Básica",       "precio": 35000,  "stock": 20, "categoria": "Ropa"},
    {"id": 2, "nombre": "Pantalón Jeans",         "precio": 89000,  "stock": 15, "categoria": "Ropa"},
    {"id": 3, "nombre": "Zapatos Deportivos",     "precio": 150000, "stock": 10, "categoria": "Calzado"},
    {"id": 4, "nombre": "Mochila Urbana",         "precio": 75000,  "stock": 8,  "categoria": "Accesorios"},
    {"id": 5, "nombre": "Audífonos Bluetooth",    "precio": 120000, "stock": 12, "categoria": "Tecnología"},
    {"id": 6, "nombre": "Reloj Clásico",          "precio": 200000, "stock": 5,  "categoria": "Accesorios"},
    {"id": 7, "nombre": "Gorra Snapback",         "precio": 28000,  "stock": 25, "categoria": "Ropa"},
    {"id": 8, "nombre": "Botella Térmica",        "precio": 45000,  "stock": 18, "categoria": "Accesorios"},
]


def obtener_todos():
    """Retorna la lista completa del catálogo."""
    return catalogo


def buscar_por_id(id_producto):
    """Busca y retorna un producto por su ID. Lanza ValueError si no existe."""
    resultado = next((p for p in catalogo if p["id"] == id_producto), None)
    if resultado is None:
        raise ValueError(f"Producto ID {id_producto} no existe.")
    return resultado


def reducir_stock(id_producto, cantidad):
    """Reduce el stock de un producto. Lanza excepciones si hay problemas."""
    producto = buscar_por_id(id_producto)
    if producto["stock"] < cantidad:
        raise ValueError(f"Stock insuficiente. Disponible: {producto['stock']}")
    producto["stock"] -= cantidad


def restaurar_stock(id_producto, cantidad):
    """Restaura el stock al cancelar un pedido."""
    producto = buscar_por_id(id_producto)
    producto["stock"] += cantidad


def mostrar_catalogo():
    """Imprime el catálogo de productos en formato tabla."""
    print("\n" + "=" * 65)
    print(f"  {'  CATÁLOGO DE PRODUCTOS':^59}")
    print("=" * 65)
    print(f"  {'ID':<4} {'Producto':<24} {'Precio':>12} {'Stock':>8} {'Categoría':<12}")
    print("─" * 65)
    for p in catalogo:
        precio = f"${p['precio']:,.0f}"
        print(f"  {p['id']:<4} {p['nombre']:<24} {precio:>12} {p['stock']:>8} {p['categoria']:<12}")
    print("=" * 65)