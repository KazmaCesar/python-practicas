# las variables que representan la cantidad de billetes disponibles
billetes_1000 = 10
billetes_500 = 10
billetes_200 = 10
billetes_100 = 10
billetes_50 = 10
billetes_20 = 10
# solicitar al usuario el monto a retirar
monto = int(input("Ingrese la cantidad a retirar: "))
print("Billetes entregados:")
#si el monto es menor a 1000 va a restar mil al manto hasta que el monto sea cero o quee no haya mas billetes
#si ya no hay billetes de 1000 pasa a los de 500 y depues ira bajando

while monto >= 1000 and billetes_1000 > 0:  #el while checa el monto y la cantidad de billetes
    print("1 billete de $1000")             #imprime el billete que se esta entregando
    monto -= 1000                           #resta 1000 al monto cada se repite el ciclo
    billetes_1000 -= 1                      #resta 1 a la cantidad de billetes disponibles

while monto >= 500 and billetes_500 > 0:    #mientas el monto sea mayor o igual a 500 y haya billetes de 500
    print("1 billete de $500")              #imprime el billete que se esta entregando  
    monto -= 500                            #resta 500 al monto cada se repite el ciclo
    billetes_500 -= 1                       #resta 1 a la cantidad de billetes disponibles

while monto >= 200 and billetes_200 > 0:    #mientas el monto sea mayor o igual a 200 y haya billetes de 200
    print("1 billete de $200")              #imprime el billete que se esta entregando
    monto -= 200                            #resta 200 al monto cada se repite el ciclo
    billetes_200 -= 1                       #resta 1 a la cantidad de billetes disponibles

while monto >= 100 and billetes_100 > 0:   #mientas el monto sea mayor o igual a 100 y haya billetes de 100
    print("1 billete de $100")             #imprime el billete que se esta entregando
    monto -= 100                           #resta 100 al monto cada se repite el ciclo 
    billetes_100 -= 1                      #resta 1 a la cantidad de billetes disponibles

while monto >= 50 and billetes_50 > 0:     #mientas el monto sea mayor o igual a 50 y haya billetes de 50
    print("1 billete de $50")              #imprime el billete que se esta entregando
    monto -= 50                            #resta 50 al monto cada se repite el ciclo
    billetes_50 -= 1                       #resta 1 a la cantidad de billetes disponibles

while monto >= 20 and billetes_20 > 0:    #mientas el monto sea mayor o igual a 20 y haya billetes de 20
    print("1 billete de $20")             #imprime el billete que se esta entregando
    monto -= 20                           #resta 20 al monto cada se repite el ciclo
    billetes_20 -= 1                      #resta 1 a la cantidad de billetes disponibles

if monto == 0:
    print("Retiro completado")          #si el monto llega a cero se imprime este mensaje
else:  #en caso que no se pueda entregar el monto exacto se entrega este mensaje por defecto
    print("No se puede entregar el monto exacto con los billetes disponibles")
