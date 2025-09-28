def factorial(n):
    # Caso base: factorial de 0 o 1 es 1
    if n == 0 or n == 1:
        return 1
    # Caso recursivo: n! = n * (n-1)!
    else:
        return n * factorial(n - 1)

# Prueba la función
numero = 5
print(f"El factorial de {numero} es {factorial(numero)}")
# Salida: El factorial de 5 es 120
