def clasificar_dia(numero_dia):
    match numero_dia:
        case 1:
            return "Lunes"
        case 2:
            return "Martes"
        case 3:
            return "Miércoles"
        case 4:
            return "Jueves"
        case 5:
            return "Viernes"
        case 6:
            return "Sábado"
        case 7:
            return "Domingo"
        case _: # Default (similar al 'else')
            return "Número de día inválido"
        
print(clasificar_dia(5)) # Salida: "Viernes"
