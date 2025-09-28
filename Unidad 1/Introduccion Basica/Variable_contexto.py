x = 10 #Variable global (contexto global)

def funcion_externa():
    x = 20 #variable local(contexto de funcion_externa)

    def funcion_interna():
        x=30    
        print("Dentro de la funcion_interna: ", x)

    funcion_interna()
    print("Dentro de la funcion_externa: ",x)

funcion_externa()
print("En el contexto global: ", x)  

#lo que entiendo es que las variables dentro de las funciones 
#no afectan a las globales y se pueden crear funciones dentro de otras 
#y al mismo tiempo usar las variables es como todo lo que esta dentro
#de esa funcion madre puede compartir 