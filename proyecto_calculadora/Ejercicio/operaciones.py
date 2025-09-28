# Función para interpretar una expresión matemática escrita como texto
def interpretar_expresion(expression):
    
    #Convierte una expresión como '2 + 3 + 4'
    #en una lista de números y el operador.

    for operador in ['+', '-', '*', '/', '^']:                  # Recorremos los 5 operadores disponibles
        if operador in expression:                              # Si el operador está dentro de la expresión
            partes = expression.split(operador)                 # Dividimos la expresión en partes usando el operador como separador
            valores = [float(p.strip()) for p in partes if p.strip() != ""]  # Convertimos cada parte a número
            return valores, operador                            # Retornamos la lista de valores y el operador encontrado
    return None, None                                           # Si no se encontró un formato válido, devolvemos None