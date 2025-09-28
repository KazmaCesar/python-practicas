import pandas as pd    # Importa la librería pandas y le asigna el alias 'pd' para abreviar

# 1. Cargar los archivos
df_estudiantes = pd.read_csv("./archivos/respuestas_estudiantes.csv")    # Lee el archivo CSV de respuestas de estudiantes y lo guarda en un DataFrame
df_correctas = pd.read_excel("./archivos/respuestas_correctas.xlsx")     #Lee el archivo Excel de respuestas correctas y lo guarda en un DataFrame

# 2. Obtener las preguntas usando métodos
preguntas = df_correctas['Pregunta'].values     # Extrae los valores de la columna 'Pregunta' del DataFrame de respuestas correctas

# 3. Crear diccionario de respuestas correctas
clave_respuestas = {} # Crea un diccionario vacío para almacenar las respuestas correctas

for i in range(df_correctas.shape[0]):                  # Recorre cada fila del DataFrame de respuestas correctas
    pregunta = df_correctas['Pregunta'].iloc[i]         # Obtiene el nombre de la pregunta en la posición i usando iloc
    respuesta = df_correctas['Respuesta'].iloc[i]       # Obtiene la respuesta correcta en la posición i usando iloc
    clave_respuestas[pregunta] = respuesta              # Almacena la pregunta y respuesta en el diccionario

# 4. Calcular puntuaciones  
df_estudiantes['Puntuación'] = 0                                            # Crea una nueva columna 'Puntuación' en el DataFrame de estudiantes con valor 0
for p in preguntas:                                                         # Recorre cada pregunta en la lista de preguntas
    respuesta_correcta = clave_respuestas[p]                                # Obtiene la respuesta correcta para la pregunta actual del diccionario
    df_estudiantes['Puntuación'] = df_estudiantes['Puntuación'].add(        # Compara las respuestas de los estudiantes con la respuesta correcta #Convierte True/False a 1/0 y suma a la puntuación existente
        (df_estudiantes[p] == respuesta_correcta).astype(int)               #Convierte True/False a 1/0 y suma a la puntuación existente
    )

# 5. Mostrar detalle completo de respuestas
df_detalle = df_estudiantes.copy()  #Crea una copia del DataFrame de estudiantes para el reporte detallado
for p in preguntas:                 # Recorre cada pregunta para marcar las respuestas incorrectas
    df_detalle[p] = df_detalle[p].where(            # Para cada pregunta, mantiene la respuesta si es correcta
        df_detalle[p] == clave_respuestas[p],       # Si es incorrecta, añade una 'X' al final de la respuesta
        df_detalle[p] + 'X'
    )

df_detalle = df_detalle.sort_values('Puntuación', ascending=False)      # Ordena el DataFrame por puntuación de forma descendente (mayor a menor)
print("Leyenda: RespuestaX = Incorrecta")                               # Muestra leyenda para las respuestas incorrectas
print(df_detalle.to_string(index=False))                                # Muestra el DataFrame detallado sin los índices

# 6. Mostrar resultados resumido
print("\n=== RESULTADOS DE LOS ESTUDIANTES ===")        # Muestra encabezado para los resultados resumidos
print(df_estudiantes[['Nombre', 'Puntuación']].sort_values('Puntuación', ascending=False).to_string(index=False)) # Selecciona solo las columnas Nombre y Puntuación, las ordena por puntuación y muestra sin índices

# 7. Guardar resultados
df_estudiantes.to_csv("resultados_examen.csv", index=False)       # Guarda el DataFrame de estudiantes con las puntuaciones en un archivo CSV index=False evita que se guarden los índices en el archivo
print("\nResultados guardados en 'resultados_examen.csv'")        # Muestra mensaje de confirmación