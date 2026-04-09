# -*- coding: utf-8 -*-
"""
main.py — Archivo principal de la Tienda Virtual
"""
 
import productos as prod
import pedidos   as ped
import historial as hist
from copy import deepcopy
 
 
class Cliente:
    def __init__(self, nombre):
        self.__nombre          = nombre
        self.__compras_totales = 0
 
    def get_nombre(self):
        return self.__nombre
 
    def get_compras_totales(self):
        return self.__compras_totales
 
    def registrar_compra(self, total):
        self.__compras_totales += total
 
    def resumen(self):
        print(f"\n  Cliente : {self.__nombre}")
        print(f"  Gastado : ${self.__compras_totales:,.0f} en esta sesion\n")
 
 
def menu_ver_productos():
    prod.mostrar_catalogo()
    print("\n  (Ingresa el ID del producto para agregarlo, o 0 para volver)")
    while True:
        try:
            id_p = int(input("  ID del producto: "))
            if id_p == 0:
                break
            cant = int(input("  Cantidad       : "))
            ped.agregar_al_pedido(id_p, cant)
        except ValueError as e:
            print(f"  Error: {e}")
        except Exception as e:
            print(f"  Error inesperado: {e}")
        continuar = input("  Agregar otro producto? (s/n): ").strip().lower()
        if continuar != "s":
            break
 
 
def menu_listar_pedido():
    ped.mostrar_pedido()
    if not ped.pedido_actual:
        return
    opcion = input("  Deseas quitar algun producto? (s/n): ").strip().lower()
    if opcion == "s":
        try:
            id_p = int(input("  ID del producto a quitar: "))
            ped.quitar_del_pedido(id_p)
        except ValueError as e:
            print(f"  Error: {e}")
 
 
def menu_confirmar_compra(cliente):
    if not ped.pedido_actual:
        print("\n  Tu carrito esta vacio. Agrega productos primero.\n")
        return
    ped.mostrar_pedido()
    total   = ped.calcular_total()
    confirm = input(f"\n  Confirmar compra por ${total:,.0f}? (s/n): ").strip().lower()
    if confirm == "s":
        snapshot = deepcopy(ped.pedido_actual)
        hist.registrar_compra(snapshot, total)
        cliente.registrar_compra(total)
        ped.limpiar_pedido()
        print(f"\n  Compra exitosa! Gracias, {cliente.get_nombre()}\n")
    else:
        print("  Compra cancelada. Tu carrito sigue intacto.\n")
 
 
def menu_historial():
    hist.mostrar_historial()
 
 
# Funciones lambda
iva               = lambda precio: precio * 0.19
tiene_stock       = lambda producto: producto["stock"] > 0
ordenar_por_precio = lambda lista: sorted(lista, key=lambda p: p["precio"])
 
 
def mostrar_extras():
    print("\n" + "=" * 65)
    print(f"  {'EXTRAS - demos de funciones lambda':^59}")
    print("=" * 65)
    todos     = prod.obtener_todos()
    con_stock = list(filter(tiene_stock, todos))
    print(f"\n  Productos con stock: {len(con_stock)} de {len(todos)}")
    baratos = ordenar_por_precio(todos)[:3]
    print("\n  Top 3 mas economicos:")
    for p in baratos:
        print(f"    - {p['nombre']:<25} ${p['precio']:,.0f}  (IVA: ${iva(p['precio']):,.0f})")
    print()
 
 
def main():
    print("\n+" + "=" * 63 + "+")
    print("|" + "  BIENVENIDO A LA TIENDA VIRTUAL".center(63) + "|")
    print("+" + "=" * 63 + "+")
 
    nombre = input("\n  Cual es tu nombre?: ").strip()
    if not nombre:
        nombre = "Cliente"
 
    cliente = Cliente(nombre)
    print(f"\n  Hola, {cliente.get_nombre()}! Explora nuestro catalogo.")
 
    opciones = {
        "1": ("Ver productos y agregar al carrito", menu_ver_productos),
        "2": ("Listar mi pedido",                   menu_listar_pedido),
        "3": ("Confirmar compra",                   lambda: menu_confirmar_compra(cliente)),
        "4": ("Ver historial de compras",            menu_historial),
        "5": ("Demos lambda",                        mostrar_extras),
        "6": ("Mi resumen de sesion",               cliente.resumen),
        "0": ("Salir",                               None),
    }
 
    while True:
        print("\n" + "-" * 45)
        print("  MENU PRINCIPAL")
        print("-" * 45)
        for clave, (texto, _) in opciones.items():
            print(f"  [{clave}] {texto}")
        print("-" * 45)
 
        opcion = input("  Selecciona una opcion: ").strip()
 
        if opcion == "0":
            print(f"\n  Hasta pronto, {cliente.get_nombre()}!\n")
            break
        elif opcion in opciones:
            _, accion = opciones[opcion]
            try:
                accion()
            except Exception as e:
                print(f"  Error inesperado: {e}")
        else:
            print("  Opcion no valida. Intenta de nuevo.")
 
 
if __name__ == "__main__":
    main()
 