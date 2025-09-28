print("\n=== ejemplo de break ===")
#Buscar un numero en una lista
numeros = [1,2,5,7,9,11,13]
buscar = 7

for num in numeros:
    print(f"Revisando el numero {num}")
    if num == buscar:
        print("Numero encontrado!")
        break