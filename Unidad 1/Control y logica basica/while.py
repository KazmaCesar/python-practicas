print("\n === Ejemplo de bluble while")
#contador ascendente 
contador = 0
while contador < 5:
    print(f"contador: {contador}")
    contador += 1 #incremento para evitar el loop infinito 

#validacion de entrada de usuario 
print("\n Valudacion de entrada: ")
password = " "
while password != "12345":
    password = input("ingrese la contraseña: ")
print("contraseña correcta!")