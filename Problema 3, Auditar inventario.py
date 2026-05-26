# ==============================================================================
# Curso: Fundamentos de Programación (213022)
# Estudiante: Jhohan Camilo Noguera Henao
# Evaluación Final POA - Fase 5
# Problema Seleccionado: Problema 3 (Auditoría de Inventario)
# Desarrollo: Estructurado y Modular
# ==============================================================================

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Módulo (Función) exigido por los requisitos de desarrollo.
    Determina la cantidad exacta a pedir para un artículo basándose en la lógica de negocio:
    - Si Stock Actual < Stock Mínimo: cantidad = Mínimo Requerido - Stock Actual
    - Si Stock Actual >= Stock Mínimo: cantidad = 0
    """
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0
        
    return cantidad_a_pedir


def generar_informe_inventario(inventario_matriz):
    """
    Función encargada de recorrer la matriz de datos, invocar la lógica 
    de negocio e imprimir el reporte final en pantalla.
    """
    print("\n==================================================")
    print("        INFORME DE PEDIDOS DE REABASTECIMIENTO    ")
    print("==================================================")
    print(f"{'Artículo':<20} | {'Cantidad a Solicitar':<20}")
    print("--------------------------------------------------")
    
    # Estructura de repetición para recorrer las filas de la matriz
    for articulo in inventario_matriz:
        # Extracción de datos según el formato: [Código, Nombre, Stock Actual, Stock Mínimo]
        nombre_articulo = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        # Llamado al módulo de lógica de negocio para calcular el reabastecimiento
        cantidad_final = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        
        # Salida: Imprimir una lista de pedidos con el nombre y la cantidad exacta
        print(f"{nombre_articulo:<20} | {cantidad_final:<20}")
        
    print("==================================================\n")


def main():
    """
    Función principal encargada de inicializar la matriz de datos 
    y coordinar la ejecución del programa.
    """
    print("--- Sistema de Auditoría de Inventario UNAD ---")
    
    # Matriz inicializada con al menos 5 artículos tal como lo exige el requerimiento.
    # Formato por fila: [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
    inventario = [
        ["ART01", "Teclados Mecánicos", 12, 15],  # Requiere (15 - 12 = 3)
        ["ART02", "Monitores Gamer",    8,  5],  # Suficiente (0)
        ["ART03", "Ratones Ópticos",    4, 10],  # Requiere (10 - 4 = 6)
        ["ART04", "Audífonos HD",      20, 20],  # Suficiente (0)
        ["ART05", "Cables HDMI 2K",     3,  8]   # Requiere (8 - 3 = 5)
    ]
    
    # Ejecutar el procesamiento y generación del informe
    generar_informe_inventario(inventario)


# Punto de entrada estándar para la ejecución del script en Python
if __name__ == "__main__":
    main()
