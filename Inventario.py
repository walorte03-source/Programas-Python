# Walberto Manuel Ortega Madera
# Grupo: 48
# Ingeniería electrónica
#Código fuente: Autoría propia

"""
Solución Problema 3 - Gestión de reabastecimiento de inventario.
Curso: Fundamentos de Programación (213022) - Fase 5.
"""
#1. Creación de la matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo requerido]
inventario = [
    ["A101", "Cuaderno", 24, 20],
    ["A102", "Lápiz", 24, 30],
    ["A103", "Borrador", 15, 10],
    ["A104", "Regla", 5, 10],
    ["A105", "Marcador", 8, 5]
]

def calcular_cantidad_a_pedir(stock_actual:int, stock_minimo:int)-> int:
    """
        Función para calcular la cantidad a pedir de un producto.
    Parámetros:
        stock_actual (int): Stock actual del producto.
        stock_minimo (int): Stock mínimo requerido del producto.
    Retorna:
        int: Cantidad a pedir. Si el stock actual es mayor o igual al mínimo, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0

def mostrar_cantidades_a_pedir(inventario:list) -> None:
    """
    Recorre la matriz de inventario y muestra el nombre de cada artículo
    junto con la cantidad exacta que debe solicitarse.
    """
    print("Listado de artículos y cantidad exacta a solicitar:")
    print("-" * 52)
    for producto in inventario:
        codigo, nombre_artículo, stock_actual, stock_minimo = producto
        cantidad_a_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre_artículo} (Código: {codigo}): {cantidad_a_pedir} unidades")

def main():
    """
    Función principal que ejecuta el programa.
    """
    mostrar_cantidades_a_pedir(inventario)

if __name__ == "__main__":
    main();
    
