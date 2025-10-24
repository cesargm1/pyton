suma = 0

while True:
    numero = input("Introduce un número: ")
    numeroNumero = int(numero)
    
    suma += numeroNumero  

    if numeroNumero == 0:
        break
    

print("La suma total es:", suma)
