"""
Módulo de historial - Guarda y muestra el historial de compras en un archivo .txt
"""
from datetime import datetime
import os

ARCHIVO_HISTORIAL = "historial_compras.txt"


def registrar_compra(items_pedido, total):
    """
    Guarda una compra en el archivo de historial.
    Cada compra incluye fecha, productos, cantidades, precios y total.
    """
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lineas = []
    lineas.append("=" * 60)
    lineas.append(f"  COMPRA REALIZADA: {fecha}")
    lineas.append("=" * 60)
    lineas.append(f"  {'Producto':<24} {'Precio Unit':>12} {'Cant':>5} {'Subtotal':>12}")
    lineas.append("-" * 60)
    for item in items_pedido:
        pu = f"${item['precio_unit']:,.0f}"
        st = f"${item['subtotal']:,.0f}"
        lineas.append(f"  {item['nombre']:<24} {pu:>12} {item['cantidad']:>5} {st:>12}")
    lineas.append("-" * 60)
    lineas.append(f"  {'TOTAL':>43} ${total:,.0f}")
    lineas.append("=" * 60)
    lineas.append("")

    with open(ARCHIVO_HISTORIAL, "a", encoding="utf-8") as f:
        f.write("\n".join(lineas) + "\n")

    print(f"    Compra registrada en '{ARCHIVO_HISTORIAL}'")


def mostrar_historial():
    """Lee e imprime el historial de compras desde el archivo."""
    if not os.path.exists(ARCHIVO_HISTORIAL):
        print("\n    Aún no hay compras registradas.\n")
        return

    print("\n" + "=" * 65)
    print(f"  {'  HISTORIAL DE COMPRAS':^59}")
    print("=" * 65)
    with open(ARCHIVO_HISTORIAL, "r", encoding="utf-8") as f:
        contenido = f.read()
    if contenido.strip():
        print(contenido)
    else:
        print("\n    Aún no hay compras registradas.\n")


def borrar_historial():
    """Elimina el archivo de historial (opción de mantenimiento)."""
    if os.path.exists(ARCHIVO_HISTORIAL):
        os.remove(ARCHIVO_HISTORIAL)
        print(f"    Historial '{ARCHIVO_HISTORIAL}' eliminado.")
    else:
        print(f"    No existe '{ARCHIVO_HISTORIAL}'")