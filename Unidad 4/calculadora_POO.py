# Definimos una clase llamada "Calculadora"
class Calculadora:  
    
    # Método constructor que se ejecuta al crear un objeto de esta clase
    def __init__(self, numero1=0, numero2=0):   # Recibe dos parámetros opcionales (numero1 y numero2), por defecto en 0
        self._numero1 = numero1                 # Guardamos el valor de numero1 en un atributo protegido llamado _numero1
        self._numero2 = numero2                 # Guardamos el valor de numero2 en un atributo protegido llamado _numero2
        self._historial = []                    # Creamos una lista vacía para almacenar el historial de operaciones
    
    # --- Getter y Setter para numero1 ---
    @property                                  # Decorador que convierte el método en un "getter"
    def numero1(self):                          # Método que devuelve el valor de _numero1
        return self._numero1                    # Retorna el valor actual de _numero1
    
    @numero1.setter                             # Decorador que convierte el método en un "setter"
    def numero1(self, nuevo_numero1):           # Método que asigna un nuevo valor a _numero1
        if type(nuevo_numero1) in (int, float): # Validamos que el nuevo valor sea un número (int o float)
            self._numero1 = nuevo_numero1       # Si es correcto, se asigna el nuevo valor a _numero1
        else:                                   # Si no es un número
            raise ValueError("Debe ser un número") # Lanzamos un error indicando que debe ser número
    
    # --- Getter y Setter para numero2 ---
    @property                                  # Decorador que convierte el método en un "getter"
    def numero2(self):                          # Método que devuelve el valor de _numero2
        return self._numero2                    # Retorna el valor actual de _numero2
    
    @numero2.setter                             # Decorador que convierte el método en un "setter"
    def numero2(self, nuevo_numero2):           # Método que asigna un nuevo valor a _numero2
        if type(nuevo_numero2) in (int, float): # Validamos que el nuevo valor sea un número (int o float)
            self._numero2 = nuevo_numero2       # Si es correcto, se asigna el nuevo valor a _numero2
        else:                                   # Si no es un número
            raise ValueError("Debe ser un número") # Lanzamos un error indicando que debe ser número
    
    # --- Métodos de operaciones ---
    def sumar(self):                            # Método para sumar numero1 y numero2
        resultado = self._numero1 + self._numero2   # Se realiza la suma de los atributos
        self._registrar_operacion('+', resultado)   # Guardamos la operación en el historial
        return resultado                            # Retornamos el resultado
    
    def restar(self):                           # Método para restar numero1 y numero2
        resultado = self._numero1 - self._numero2   # Se realiza la resta de los atributos
        self._registrar_operacion('-', resultado)   # Guardamos la operación en el historial
        return resultado                            # Retornamos el resultado
    
    def multiplicar(self):                      # Método para multiplicar numero1 y numero2
        resultado = self._numero1 * self._numero2   # Se realiza la multiplicación de los atributos
        self._registrar_operacion('*', resultado)   # Guardamos la operación en el historial
        return resultado                            # Retornamos el resultado
    
    def dividir(self):                          # Método para dividir numero1 entre numero2
        resultado = self._numero1 / self._numero2   # Se realiza la división de los atributos
        self._registrar_operacion('/', resultado)   # Guardamos la operación en el historial
        return resultado                            # Retornamos el resultado
    
    # --- Métodos de apoyo ---
    def _registrar_operacion(self, operador, resultado):  # Método privado para guardar operaciones en el historial
        self._historial.append({                         # Se agrega un diccionario a la lista _historial
            'operacion': f"{self._numero1} {operador} {self._numero2}",  # Ejemplo: "5 + 3"
            'resultado': resultado                       # Se guarda el resultado de la operación
        })
    def ver_historial(self):                    # Método para mostrar todas las operaciones guardadas
        if not self._historial:                 # Verificamos si el historial está vacío
            print("No hay operaciones en el historial.") # Mensaje si no hay operaciones
            return                              # Terminamos el método
        print("\n--- Historial de Operaciones ---")   # Encabezado del historial
        contador = 1                            # Inicializamos un contador para numerar las operaciones
        for operacion in self._historial:       # Recorremos cada operación del historial
            print(f"{contador}. {operacion['operacion']} = {operacion['resultado']}") # Mostramos operación y resultado
            contador += 1                       # Incrementamos el contador en 1 por cada operación
# Función para interpretar una expresión matemática escrita como texto
def interpretar_expression(expression):         
    for operador in ['+', '-', '*', '/']:       # Recorremos los 4 operadores básicos
        if operador in expression:              # Si el operador está dentro de la expresión
            partes = expression.split(operador) # Dividimos la expresión en dos partes (antes y después del operador)
            if len(partes) == 2:                # Verificamos que haya exactamente 2 partes
                num1 = float(partes[0].strip()) # Convertimos la primera parte a número (quitando espacios)
                num2 = float(partes[1].strip()) # Convertimos la segunda parte a número (quitando espacios)
                return num1, num2, operador     # Retornamos los dos números y el operador
    return None                                 # Si no se encontró un formato válido, devolvemos None
# Función principal que maneja la interacción con el usuario
def main():
    calc = Calculadora()   # Creamos un objeto de la clase Calculadora
    print("Calculadora Básica. Escribe 'salir' para terminar o 'historial' para ver operaciones.\n")
    
    while True:   # Bucle infinito para seguir preguntando al usuario
        entrada = input("Ingresa la operación (ejemplo: 5 + 5): ")  # Pedimos al usuario una operación
        
        if entrada.strip().lower() == "salir":      # Si el usuario escribe "salir"
            print("¡Hasta pronto!")                 # Mensaje de despedida
            break                                   # Rompemos el bucle y terminamos el programa
        
        if entrada.strip().lower() == "historial":  # Si el usuario escribe "historial"
            calc.ver_historial()                    # Mostramos el historial de operaciones
            continue                                # Saltamos al siguiente ciclo del bucle
        
        resultado = interpretar_expression(entrada) # Intentamos interpretar la operación ingresada
        if not resultado:                           # Si no se pudo interpretar (None)
            print("Expresión no válida. Usa el formato: número operador número (ej. 5 + 5)\n")
            continue                                # Pedimos otra entrada al usuario
        
        num1, num2, operador = resultado            # Desempaquetamos la tupla (num1, num2, operador)
        calc.numero1 = num1                         # Asignamos el primer número al atributo numero1
        calc.numero2 = num2                         # Asignamos el segundo número al atributo numero2
        
        if operador == '+':                         # Si el operador es suma
            print("Resultado:", calc.sumar())       # Ejecutamos la suma y mostramos el resultado
        elif operador == '-':                       # Si el operador es resta
            print("Resultado:", calc.restar())      # Ejecutamos la resta y mostramos el resultado
        elif operador == '*':                       # Si el operador es multiplicación
            print("Resultado:", calc.multiplicar()) # Ejecutamos la multiplicación y mostramos el resultado
        elif operador == '/':                       # Si el operador es división
            print("Resultado:", calc.dividir())     # Ejecutamos la división y mostramos el resultado
# Punto de entrada del programa
if __name__ == "__main__":   # Verificamos si este archivo se está ejecutando directamente
    main()                   # Si es así, llamamos a la función principal
