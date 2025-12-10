def calcular_descuento_porcentaje(precio, porcentaje):
    """
    Aplica un descuento porcentual al precio.

    Args:
        precio (float): El precio original del producto.
        porcentaje (float): El porcentaje de descuento a aplicar (0 a 100).

    Returns:
        float: El precio final después del descuento.

    Raises:
        ValueError: Si el porcentaje no está entre 0 y 100.
    """
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("El porcentaje debe ser un valor entre 0 y 100.")
    
    factor_descuento = 1 - (porcentaje / 100)
    precio_final = precio * factor_descuento
    
    return round(precio_final, 2)

# Código de ejecución (basado en la estructura mostrada en la captura)
if __name__ == '__main__':
    # Ejemplo de uso
    precio_original = 100.0
    descuento_aplicado = 15.0
    precio_final = calcular_descuento_porcentaje(precio_original, descuento_aplicado)
    
    print(f"Precio original: ${precio_original}")
    print(f"Descuento: {descuento_aplicado}%")
    print(f"Precio final: ${precio_final}")