#Credenciales que piede el ejercicio

Usuario_correcto = "admin"
clave_correcta = "1234"
intentos = 3

print("=== Sistema de Inicio de Sesion ===")

while intentos > 0: #si los intentos llegan a cero se bloquea el acceso


    usuario = input("Ingrese su usuario: ")  #mostrar el mensaje para que el usuario ingrese su nombre de usuario
    clave = input("Ingrese su clave: ")      #mostrar el mensaje para que el usuario ingrese su clave

    while usuario == "" or clave == "":                                             #verifica que no se ingresen campos vacios
        print("El usuario y la clave no pueden estar vacios. Intente de nuevo.")    #permite al usuario saber que no puede dejar campos vacioss
        
        usuario = input("Ingrese su usuario: ")                 #pedir de nuevo el usuario
        clave = input("Ingrese su clave: ")                     #pedir de nuevo la clave

    if usuario == Usuario_correcto and clave == clave_correcta: #si el usuario y la clave son correctos
        print("Inicio de sesion exitoso. Bienvenido!")          #manda mensaje de bienvenida
        break                                                   #si el usuario y la clave son correctos se sale del ciclo y cierra el programa

    else:                                                       #si el usuario o la clave son incorrectos
        intentos -= 1                                           #resta 1 a los intentos disponibles
        print("Usuario o clave incorrecta.")                    #mensaje que aparece si el usuario o la clave son incorrectos
 
        if intentos > 0:                                        #si aun hay intentos disponibles
            print(f"intentos restantes: {intentos}")             #muestra los intentos restantes
                
        else:
            print("Se han agotado los intentos. Acceso bloqueado.") #el mensaje que aparece si se agotan los intentos
























#titulo del trabajo 
#especificar lo que me pide el ejercicio
#pegar imagenes del codigo 
#poner como funciona cada linea de codigo 
#fotos del codigo funcionando
#subir en rar el codigo