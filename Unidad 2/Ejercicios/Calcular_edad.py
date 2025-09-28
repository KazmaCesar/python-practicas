#año de nacimiento
from datetime import date                        #importar la clase date del módulo datetime
hoy = date.today()                               #obtener la fecha de hoy

while True:
    try:
        print("ingresa tu año de nacimiento")                                          #mensaje para ingresar el año de nacimiento
        año_nacimiento = int(input())                                                  #guardamos el año en la variable año_nacimiento
        if año_nacimiento == 0 or año_nacimiento > hoy.year-5 or año_nacimiento < 1900:      #si el año es 0 o mayor a 2024 o menor a 1900
            print("El año no es válido, intenta de nuevo.")                            #mensaje de error si el año no es válido                                                     
        else:
            break                                                                      #salir del bucle si el año es válido
    except ValueError: 
         print("Ingresa un número válido.")                                           #mensaje de error si la entrada no es un número válido

#dia de nacimiento
while True:
    try:
        print("ingresa tu día de nacimiento")                       #mensaje para ingresar el día de nacimiento
        dia_nacimiento = int(input())                               #guardamos el día en la variable dia_nacimiento
        if dia_nacimiento == 0 or dia_nacimiento > 31:              #si el día es 0 o mayor a 31
            print("El día no es válido, intenta de nuevo.")         #mensaje de error si el día no es válido
        else: 
            break                                                  #salir del bucle si el día es válido
    except ValueError:
        print("Ingresa un número válido.")                         #mensaje de error si la entrada no es un número válido

#mes de nacimiento
while True: #
    try:
        print("ingresa tu mes de nacimiento")                       #mensaje para ingresar el mes de nacimiento
        mes_nacimiento = int(input())                               #guardamos el mes en la variable mes_nacimiento
        if mes_nacimiento == 0 or mes_nacimiento > 12:              #si el mes es 0 o mayor a 12
            print("El mes no es válido, intenta de nuevo.")         #mensaje de error si el mes no es válido
        else:
            break                                                   #salir del bucle si el mes es válido
    except ValueError:
        print("Ingresa un número válido.")                          #mensaje de error si la entrada no es un número válido

#mostrar fecha y calcular edad

fecha_nacimiento = str(dia_nacimiento) + "-" + str(mes_nacimiento) + "-" + str(año_nacimiento)  #concatenar el día, mes y año de nacimiento en formato dd-mm-aaaa como lo pide el ejercicio
print("Fecha de nacimiento es:", fecha_nacimiento)                                              #mostrar la fecha de nacimiento
edad = hoy.year - año_nacimiento                 #calcular la edad restando el año actual menos el año de nacimiento  
print(f"El cliente tiene {edad} años de edad.")  #mostrar la edad del clientew
