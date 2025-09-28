# Importamos la clase Calculadora desde el archivo calculadora.py
from calculadora import Calculadora
# Importamos la función interpretar_expresion desde el archivo operaciones.py
from operaciones import interpretar_expresion
# Función principal que maneja la interacción con el usuario
def main():
    calc = Calculadora()                     # Creamos un objeto de la clase Calculadora
    print("Calculadora Avanzada")            # Mensaje de bienvenida
    print("Escribe 'salir' para terminar o 'historial' para ver operaciones.\n")
    while True:                              # Bucle infinito para seguir preguntando al usuario
        entrada = input("Ingresa la operación (ej: 2 + 3 + 4 o 2 ^ 3): ")  # Pedimos al usuario una operación
        if entrada.strip().lower() == "salir":  # Si el usuario escribe "salir"
            print("¡Hasta pronto!")         # Mensaje de despedida
            break                           # Rompemos el bucle y terminamos el programa
        if entrada.strip().lower() == "historial":  # Si el usuario escribe "historial"
            calc.ver_historial()            # Mostramos el historial de operaciones
            continue                        # Saltamos al siguiente ciclo del bucle
        # Intentamos interpretar la expresión ingresada por el usuario
        valores, operador = interpretar_expresion(entrada)
        if not valores:                     # Si no se pudieron obtener valores válidos
            print("Expresión no válida. Intenta de nuevo.")  # Mensaje de error
            continue                        # Pedimos otra entrada al usuario
        # Limpiamos los valores previos y cargamos los nuevos
        calc.limpiar_valores()              # Vaciamos la lista de valores actual
        for v in valores:                   # Recorremos cada valor obtenido
            calc.agregar_valor(v)           # Agregamos cada valor a la calculadora
        try:                               # Intentamos ejecutar la operación
            if operador == '+':             # Si el operador es suma
                print("Resultado:", calc.sumar())  # Ejecutamos la suma y mostramos el resultado
            elif operador == '-':           # Si el operador es resta
                print("Resultado:", calc.restar())  # Ejecutamos la resta y mostramos el resultado
            elif operador == '*':           # Si el operador es multiplicación
                print("Resultado:", calc.multiplicar())  # Ejecutamos la multiplicación y mostramos el resultado
            elif operador == '/':           # Si el operador es división
                print("Resultado:", calc.dividir())  # Ejecutamos la división y mostramos el resultado
            elif operador == '^':           # Si el operador es potencia
                print("Resultado:", calc.potencia())  # Ejecutamos la potencia y mostramos el resultado
        except Exception as e:              # Si ocurre algún error durante la operación
            print("Error:", e)              # Mostramos el mensaje de error
# Punto de entrada del programa
if __name__ == "__main__":                  # Verificamos si este archivo se está ejecutando directamente
    main()                                  # Si es así, llamamos a la función principal