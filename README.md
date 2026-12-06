# Fase 5 – Evaluación Final POA · Problema 2

**Universidad Nacional Abierta y a Distancia – UNAD**
Curso: Fundamentos de Programación (213022) · Grupo 213022_105
Estudiante: Gustavo Gabriel Garcia Acevedo · Ingeniería Electrónica · Centro Corozal

## Problema 2: Promoción sobre el menú de un restaurante

Un restaurante guarda su menú en una matriz con el formato
`[Nombre del producto, Categoría, Precio base]`.
El programa aplica un **15 % de descuento** a los productos que cumplen las dos condiciones:

1. Pertenecen a la categoría objetivo (`"Plato fuerte"`), **y**
2. Su precio base es **mayor** al umbral establecido (`$25.000`).

Si no se cumplen ambas condiciones, se mantiene el precio base.

## Archivos

| Archivo | Descripción |
|---|---|
| `fase5_problema2_menu_restaurante.py` | Código fuente de la solución en Python |
| `Sustentacion_Fase5_GustavoGarcia.mp4` | Video de sustentación (se agrega después) |

## Cómo ejecutarlo

```
python3 fase5_problema2_menu_restaurante.py
```

En Windows: `python fase5_problema2_menu_restaurante.py`

## Estructura de la solución

- **Matriz** `menu`: 9 productos en 4 categorías (Plato fuerte, Entrada, Bebida, Postre).
- **Función** `calcular_precio_final(categoria, precio_base)`: evalúa las dos condiciones con `if/else` y retorna el precio final.
- **Función** `formatear_pesos(valor)`: muestra los valores como moneda colombiana.
- **Procedimiento** `mostrar_informe(matriz)`: recorre la matriz con un ciclo `for` y muestra el nombre, el precio base y el precio final de cada producto.

## Resultado

| Producto | Precio base | Precio final |
|---|---:|---:|
| Bandeja paisa | $32.000 | $27.200 |
| Mojarra frita | $38.000 | $32.300 |
| Sancocho de gallina | $25.000 | $25.000 |
| Arroz con pollo | $22.000 | $22.000 |
| Patacón con hogao | $12.000 | $12.000 |
| Arepa con queso | $8.000 | $8.000 |
| Cóctel de la casa | $28.000 | $28.000 |
| Limonada de coco | $9.000 | $9.000 |
| Torta tres leches | $10.000 | $10.000 |

Solo 2 de los 9 productos reciben la promoción.
