# Creacion de un arrar unidimencional (lista)

notas_estudiantes = [85, 92, 78, 90, 88]

print("Array Unidimencional - Notas de estudiantes: ")
print(notas_estudiantes)
# recordatorio de array con for 
print("\nRecorriendo el array")

for i, nota in enumerate(notas_estudiantes):
    print(f"Estudiante {i+1}: {nota}")    