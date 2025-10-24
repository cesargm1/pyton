print("Contador de vocales \n-------------------")
suma = 0
vocales = ["a", "e" , "i" , "o", "u"]
palabra = input("Introduce una palabra: ")

for index, item in enumerate(palabra):
    
    if(item in vocales) : 
        suma += 1
        
        

print(f"El numero de vocales de la palabra {palabra} es de: {suma}")