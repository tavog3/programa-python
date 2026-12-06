# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 2: Promoción sobre el menú de un restaurante

Estudiante: Gustavo Gabriel Garcia Acevedo
Programa: Ingeniería Electrónica - Centro Corozal

Descripción:
    El menú del restaurante se guarda en una matriz donde cada fila tiene
    el formato [Nombre del producto, Categoría, Precio base].
    El programa aplica un 15 % de descuento a los productos que
    pertenecen a la categoría objetivo Y cuyo precio base es mayor
    al umbral establecido. Si no se cumplen ambas condiciones, se
    conserva el precio base.
"""

# ---------------------------------------------------------------
# Constantes de la promoción (definidas previamente)
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Plato fuerte"   # categoría a la que aplica la promoción
UMBRAL_PRECIO = 25000                 # el precio base debe ser MAYOR a este valor (COP)
PORCENTAJE_DESCUENTO = 0.15           # 15 % de descuento

# ---------------------------------------------------------------
# Matriz del menú: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menu = [
    ["Bandeja paisa",       "Plato fuerte", 32000],
    ["Mojarra frita",       "Plato fuerte", 38000],
    ["Sancocho de gallina", "Plato fuerte", 25000],
    ["Arroz con pollo",     "Plato fuerte", 22000],
    ["Patacón con hogao",   "Entrada",      12000],
    ["Arepa con queso",     "Entrada",       8000],
    ["Cóctel de la casa",   "Bebida",       28000],
    ["Limonada de coco",    "Bebida",        9000],
    ["Torta tres leches",   "Postre",       10000],
]


def calcular_precio_final(categoria, precio_base):
    """
    Calcula el precio final de un producto.

    Parámetros:
        categoria   (str):   categoría del producto.
        precio_base (float): precio base del producto.

    Retorna:
        float: precio con 15 % de descuento si el producto pertenece a la
               categoría objetivo y su precio base es mayor al umbral;
               en caso contrario, el mismo precio base.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base - (precio_base * PORCENTAJE_DESCUENTO)
    else:
        precio_final = precio_base
    return precio_final


def formatear_pesos(valor):
    """Devuelve el valor con formato de moneda colombiana, por ejemplo $27.200."""
    return "$" + format(round(valor), ",").replace(",", ".")


def mostrar_informe(matriz):
    """Recorre la matriz del menú e imprime el informe de precios."""
    print("=" * 78)
    print("        RESTAURANTE - INFORME DE PROMOCIÓN SOBRE EL MENÚ")
    print("=" * 78)
    print("Categoría objetivo :", CATEGORIA_OBJETIVO)
    print("Umbral de precio   : mayor a", formatear_pesos(UMBRAL_PRECIO))
    print("Descuento aplicado :", int(PORCENTAJE_DESCUENTO * 100), "%")
    print("-" * 78)
    print(f"{'Producto':<22}{'Categoría':<15}{'Precio base':>13}{'Precio final':>14}  {'Promoción':<10}")
    print("-" * 78)

    productos_con_descuento = 0

    for fila in matriz:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]

        precio_final = calcular_precio_final(categoria, precio_base)

        if precio_final < precio_base:
            promocion = "Sí (15 %)"
            productos_con_descuento = productos_con_descuento + 1
        else:
            promocion = "No"

        print(f"{nombre:<22}{categoria:<15}{formatear_pesos(precio_base):>13}"
              f"{formatear_pesos(precio_final):>14}  {promocion:<10}")

    print("-" * 78)
    print("Total de productos en el menú :", len(matriz))
    print("Productos con promoción       :", productos_con_descuento)
    print("=" * 78)


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
if __name__ == "__main__":
    mostrar_informe(menu)
