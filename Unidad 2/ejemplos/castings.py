# De cadena a entero
edad = "25"
edad_entero = int(edad)
print(f"Edad como entero: {edad_entero} (tipo: {type(edad_entero)})")

# De flotante a entero (trunca decimales)
precio = 99.95
precio_entero = int(precio)
print(f"Precio truncado: {precio_entero}")  # 99

# De booleano a entero
activo = True
activo_entero = int(activo)
print(f"Booleano a entero: {activo_entero}")  # 1


# De cadena a flotante
peso = "65.5"
peso_flotante = float(peso)
print(f"\nPeso como flotante: {peso_flotante} (tipo: {type(peso_flotante)})")

# De entero a flotante
cantidad = 100
cantidad_flotante = float(cantidad)
print(f"Entero a flotante: {cantidad_flotante}")  # 100.0

# De booleano a flotante
valido = False
valido_flotante = float(valido)
print(f"Booleano a flotante: {valido_flotante}")  # 0.0


# De entero a cadena
codigo = 404
codigo_cadena = str(codigo)
print(f"\nCódigo como cadena: '{codigo_cadena}' (tipo: {type(codigo_cadena)})")

print(f"\nCódigo como cadena: '{codigo_cadena}' (tipo: {type(codigo_cadena)})")

# De lista a cadena
numeros = [1, 2, 3]
numeros_cadena = str(numeros)
print(f"Lista a cadena: {numeros_cadena}")  # "[1, 2, 3]"

# De booleano a cadena
es_valido = True
es_valido_cadena = str(es_valido)
print(f"Booleano a cadena: {es_valido_cadena}")  # "True"

# De entero a booleano
print("\nConversiones a booleano:")
print("Cero:", bool(0))               # False
print("Uno:", bool(1))                # True
print("Cien:", bool(100))             # True

# De cadena a booleano
print("Cadena vacía:", bool(""))      # False
print("Texto:", bool("Hola"))         # True

# De lista a booleano 
print("Lista vacía:", bool([]))       # False 
print("Lista con datos:", bool([1, 2]))   # True

# A lista 
cadena = "Python"
lista_caracteres = list(cadena)
print(f"\nCadena a lista: {lista_caracteres}")   # ['P', 'y', 't', 'h', 'o', 'n']

# A conjunto (elimina duplicados) 
lista_repetida = [1, 2, 2, 3, 3] 
conjunto_unico = set(lista_repetida) 
print(f"Lista a conjunto: {conjunto_unico}")     # {1, 2, 3}

# A tupla 
rango = range(3) 
tupla_rango = tuple(rango) 
print(f"Range a tupla: {tupla_rango}")           # (0, 1, 2)

