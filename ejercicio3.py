numero = input("Introduce un numero:")
numeroNumero = int(numero)

if(numeroNumero == 0):
 print("El numero es 0")
elif (numeroNumero < 0):
    print(f"Numero {numeroNumero} es negativo")
    
elif (numeroNumero > 0):
    print(f"Numero {numeroNumero} es positivo")
    
    if(numeroNumero % 2 == 0):
         print(f"Numero {numeroNumero} es par")
    else:
        print(f"El número {numeroNumero} es impar")


