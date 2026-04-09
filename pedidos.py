"""
Módulo de pedidos - Gestiona el carrito y los pedidos del cliente
"""

import productos as prod

# Pedido actual (carrito de compras): lista de ítems
pedido_actual = []


def agregar_al_pedido(id_producto, cantidad):
    """
    Agrega un producto al pedido actual.
    Verifica stock y actualiza si el producto ya estaba en el carrito.
    """
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor a cero.")

    producto = prod.buscar_por_id(id_producto)          # lanza ValueError si no existe
    prod.reducir_stock(id_producto, cantidad)            # lanza ValueError si no hay stock

    # Si el producto ya está en el carrito, suma la cantidad
    for item in pedido_actual:
        if item["id"] == id_producto:
            item["cantidad"] += cantidad
            item["subtotal"] = item["cantidad"] * item["precio_unit"]
            print(f"  ✔  Actualizado: {producto['nombre']} → {item['cantidad']} uds.")
            return

    pedido_actual.append({
        "id":          id_producto,
        "nombre":      producto["nombre"],
        "precio_unit": producto["precio"],
        "cantidad":    cantidad,
        "subtotal":    producto["precio"] * cantidad,
    })
    print(f"    Agregado: {producto['nombre']} x{cantidad}")


def quitar_del_pedido(id_producto):
    """Elimina un producto del pedido y restaura su stock."""
    for i, item in enumerate(pedido_actual):
        if item["id"] == id_producto:
            prod.restaurar_stock(id_producto, item["cantidad"])
            pedido_actual.pop(i)
            print(f"    Eliminado del carrito: {item['nombre']}")
            return
    raise ValueError(f"El producto ID {id_producto} no está en tu pedido.")


def calcular_total():
    """Retorna el valor total del pedido actual."""
    return sum(item["subtotal"] for item in pedido_actual)


def limpiar_pedido():
    """Vacía el carrito sin restaurar stock (después de confirmar compra)."""
    pedido_actual.clear()


def mostrar_pedido():
    """Imprime el carrito de compras actual."""
    if not pedido_actual:
        print("\n   Tu carrito está vacío.\n")
        return

    print("\n" + "═" * 65)
    print(f"  {'  MI PEDIDO':^59}")
    print("═" * 65)
    print(f"  {'#':<4} {'Producto':<24} {'Precio Unit':>12} {'Cant':>5} {'Subtotal':>12}")
    print("─" * 65)
    for i, item in enumerate(pedido_actual, 1):
        pu = f"${item['precio_unit']:,.0f}"
        st = f"${item['subtotal']:,.0f}"
        print(f"  {i:<4} {item['nombre']:<24} {pu:>12} {item['cantidad']:>5} {st:>12}")
    print("─" * 65)
    total = f"${calcular_total():,.0f}"
    print(f"  {'TOTAL':>47} {total:>12}")
    print("═" * 65)