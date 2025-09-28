def calcular_iva(precio):
    """Calcula el IVA del 19% sobre un precio"""
    iva = precio * 0.19
    return iva  # Retorna el valor calculado

# Uso de la función con return
precio_producto = 10000
monto_iva = calcular_iva(precio_producto)  # Capturamos el valor retornado
total = precio_producto + monto_iva

print(f"IVA calculado: ${monto_iva:.0f}")
print(f"Total a pagar: ${total:.0f}")
