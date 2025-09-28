# Ejemplo 1: Bucle que se detiene cuando ingresas "stop"
print("Di 'stop' para terminar:")

while True:  # Bucle infinito
    palabra = input("> ")
    if palabra == "stop":
        break  # Rompe el bucle
    print(f"Dijiste: {palabra}")

print("¡Terminado!")
