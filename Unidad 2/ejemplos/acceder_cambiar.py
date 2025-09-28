#Creacion de listas unidimensionales 
frutas = ["Manzana", "Banana", "cereza", "Durazno"]
print("Lista original:", frutas)

#acceso por inidice 

print("\n Aceediendo a alementos")
print("Primera fruta: ", frutas[0])
print("Ultima fruta: ", frutas[3])

#Modificar por indice 
frutas[1] = "pera"

print("\n Despues de modificar el segundo elemento: ",frutas)

#Metodos basicos
frutas.append("uva") #agregar al final
print("\nDespues demodificar append ('uva') :" ,frutas)

frutas.insert(2, "kiwi") #insertar en posicion 2 
print("Despues de inster (2, kiwi):" ,frutas )

frutas.remove("cereza") #eliminar por valor
print("Despues de remove ('cereza'): ", frutas)

#operaciones con listas 

verduras = ["zanahoria", "espinaca"]
lista_compra = frutas + verduras #concatenacion 
print("lista de compras concatencaion:", lista_compra)

lista_repetida = verduras * 2
print("lista repetida", lista_repetida)