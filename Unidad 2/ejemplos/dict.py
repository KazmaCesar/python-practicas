# Creación de diccionario (clave-valor)
estudiante = {
    "nombre": "Ana",
    "edad": 22,
    "carrera": "Ingeniería",
    "materias": ["Cálculo", "Programación"]
}

print("\n Ejemplo de Diccionario:")
print("Datos completos:", estudiante)
print("Nombre del estudiante:", estudiante["nombre"])

# Modificación
estudiante["edad"] = 23
estudiante["semestre"] = 5  # Añadir nueva clave

print("\nDespués de modificaciones:")
for clave, valor in estudiante.items():
    print(f"{clave}: {valor}")
