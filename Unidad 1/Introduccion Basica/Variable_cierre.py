def crear_contador():
    count = 0 #variable de cierre

    def incrementar():
        nonlocal count #Indica que usaremos la variable de ambito superior
        count +=1
        return count
    
    return incrementar

    

contador = crear_contador()
print(contador()) 
print(contador()) 
print(contador()) 