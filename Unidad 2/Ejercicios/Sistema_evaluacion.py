print("Sistema de Evaluación")   
print("=======================") 
while True:         # Bucle principal
    try:            # Intentar obtener el número de alumnos
        #crear lista de alumnos del tamaño que el usuario indique
        print("Ingresa el numero de alumnos a evaluar:")        #mensaje para ingresar el número de alumnos
        num_alumnos = int(input())                              #leer el número de alumnos y guardarlo en una variable
        alumnos = []                                            #crear una lista vacía para almacenar los datos de los alumnos 
                                         #ingresar nombre y calificación de cada alumno y validar
        for i in range(num_alumnos):    #un bucle que itera desde 0 hasta num_alumnos - 1
            while True:                 #bucle para ingresar y validar la calificación
                try:
                     print(f"Ingresa la nota del alumno {i + 1}:")                #mensaje para ingresar la calificación de cada alumno recordando que i empieza en 0
                     calificacion = float(input())                                #leer la calificación y convertirla a float 
                     if calificacion < 0 or calificacion > 100:                   #validar que la calificación esté entre 0 y 100
                         print("La calificación no es válida, intenta de nuevo.") #mensaje de error si la calificación no es válida
                     else:
                         break                                                    #salir del bucle si la calificación es válida
            
                except ValueError:
                    print("La calificación no es válida, intenta de nuevo.")     #mensaje de error si la entrada no es un número válido

            while True:            #bucle para ingresar y validar el nombre
                try:                
                    print(f"Ingresa el nombre del alumno {i + 1}:")              #mensaje para ingresar el nombre del alumno recorriendo i
                    nombre = input()                                             #leer el nombre del alumno y guardarlo en la lista
                    if not nombre:                                               #validar que el nombre no esté vacío
                        print("El nombre no es válido, intenta de nuevo.")       #mensaje de error si el nombre está vacío
                    else:
                        break    #salir del bucle si el nombre es válido
                except ValueError:
                    print("El nombre no es válido, intenta de nuevo.")          #mensaje de error si la entrada no es válida
            alumnos.append((nombre, calificacion))                  #agregar una tupla con el nombre y la calificación a la lista de alumnos
        break                                                       #salir del bucle principal si todo es válido
    except ValueError:                                              #en caso de error en la entrada del número de alumnos
        print("Ingresa un número válido.")

print("\nResultados de la Evaluación:")   #mensaje para mostrar los resultados de la evaluación
for i in range(num_alumnos):              #bucle para recorrer la lista de alumnos
    nombre, calificacion = alumnos[i]                                   #desempaquetar la tupla en nombre y calificación
    if calificacion >= 60 and calificacion <= 100:                      #validar si el alumno tiene entre 60 y 100
        estado = "Aprobado"                                             #imprimir "Aprobado"
    elif calificacion >= 0 and calificacion < 60:                       #validar si el alumno tiene entre 0 y 59
        estado = "Reprobado"                                            #imprimir "Reprobado"
    print(f"|Alumno: {nombre}, |Calificación: {calificacion}, |Estado: {estado}")    #va a imprimir el alumno y su calificación junto con su estado
