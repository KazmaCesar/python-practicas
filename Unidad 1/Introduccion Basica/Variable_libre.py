def funcion_externa():
    x  = 10 #Varieble libre para la funcion interna 

    def funcion_interna():
        print(x) #accede a la variable libre x de la funcion externa 
    return funcion_interna


mi_funcion = funcion_externa()
mi_funcion()

#hacer una diagrama de como funciona