print("\n=== Ejemplo de continue ===")
# Imprimir solo números pares
print("Números pares del 1 al 10:")

for i in range(1, 11):
    if i % 2 != 0:  # Si es impar
        continue    # Saltar a la siguiente iteración
    print(i)
