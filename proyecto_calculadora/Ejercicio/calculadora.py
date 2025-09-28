class Calculadora:
    # Método constructor que se ejecuta al crear un objeto de esta clase
    def __init__(self):
        self._valores = []          # Creamos una lista vacía para almacenar múltiples valores
        self._historial = []        # Creamos una lista vacía para guardar el historial de operaciones
    
    # Método para agregar un número a la lista de valores
    def agregar_valor(self, valor):
        """Agrega un número a la lista de valores"""
        if isinstance(valor, (int, float)):  # Validamos que el valor sea un número (int o float)
            self._valores.append(valor)      # Si es correcto, lo agregamos a la lista de valores
        else:                                # Si no es un número
            raise ValueError("Debe ser un número")  # Lanzamos un error indicando que debe ser número
    
    # Método para limpiar todos los valores almacenados
    def limpiar_valores(self):
        """Limpia todos los valores almacenados"""
        self._valores = []                   # Reemplazamos la lista de valores por una lista vacía
    
    # Método para sumar todos los valores en la lista
    def sumar(self):
        resultado = sum(self._valores)       # Sumamos todos los valores usando la función sum()
        self._registrar_operacion(" + ", resultado)  # Guardamos la operación en el historial
        return resultado                     # Retornamos el resultado
    
    # Método para restar todos los valores en la lista
    def restar(self):
        if not self._valores:                # Verificamos si la lista de valores está vacía
            return 0                         # Si está vacía, retornamos 0
        resultado = self._valores[0]         # Tomamos el primer valor como punto de partida
        for n in self._valores[1:]:          # Recorremos los valores restantes (desde el segundo en adelante)
            resultado -= n                   # Restamos cada valor al resultado acumulado
        self._registrar_operacion(" - ", resultado)  # Guardamos la operación en el historial
        return resultado                     # Retornamos el resultado
    
    # Método para multiplicar todos los valores en la lista
    def multiplicar(self):
        if not self._valores:                # Verificamos si la lista de valores está vacía
            return 0                         # Si está vacía, retornamos 0
        resultado = 1                        # Inicializamos el resultado en 1 (elemento neutro de la multiplicación)
        for n in self._valores:              # Recorremos todos los valores
            resultado *= n                   # Multiplicamos cada valor al resultado acumulado
        self._registrar_operacion(" * ", resultado)  # Guardamos la operación en el historial
        return resultado                     # Retornamos el resultado
    
    # Método para dividir todos los valores en la lista
    def dividir(self):
        if not self._valores:                # Verificamos si la lista de valores está vacía
            return 0                         # Si está vacía, retornamos 0
        resultado = self._valores[0]         # Tomamos el primer valor como punto de partida
        for n in self._valores[1:]:          # Recorremos los valores restantes (desde el segundo en adelante)
            if n == 0:                       # Verificamos si estamos intentando dividir entre 0
                raise ZeroDivisionError("No se puede dividir entre 0")  # Lanzamos error de división por cero
            resultado /= n                   # Dividimos el resultado acumulado entre el valor actual
        self._registrar_operacion(" / ", resultado)  # Guardamos la operación en el historial
        return resultado                     # Retornamos el resultado
    
    # Método para calcular la potencia entre dos valores
    def potencia(self):
        if len(self._valores) != 2:          # Verificamos que haya exactamente 2 valores
            raise ValueError("La operación de potencia requiere exactamente 2 valores")  # Lanzamos error si no hay 2 valores
        resultado = self._valores[0] ** self._valores[1]  # Calculamos la potencia (base ^ exponente)
        self._registrar_operacion(" ^ ", resultado)  # Guardamos la operación en el historial
        return resultado                     # Retornamos el resultado
    
    # Método privado para registrar operaciones en el historial
    def _registrar_operacion(self, operador, resultado):
        operacion = f" {operador} ".join(str(v) for v in self._valores)  # Creamos cadena con los valores y operador
        self._historial.append(f"{operacion} = {resultado}")  # Agregamos la operación completa al historial
    
    # Método para mostrar el historial de operaciones
    def ver_historial(self):
        if not self._historial:              # Verificamos si el historial está vacío
            print("No hay operaciones registradas.")  # Mensaje si no hay operaciones
        else:
            print("\n--- Historial ---")     # Encabezado del historial
            for i, op in enumerate(self._historial, 1):  # Recorremos el historial con índice empezando en 1
                print(f"{i}. {op}")          # Mostramos cada operación numerada