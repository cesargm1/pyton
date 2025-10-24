def mostrar_menu():
    print("=== MENÚ ===")
    print("1. Saludar")
    print("2. Mostrar números del 1 al 5")
    print("3. Mostrar tu nombre 3 veces")
    print("4. Salir")
    


def saludar():
    nombre = input("Introduce tu nombre: ")
    print(f"Hola, {nombre}!")

saludar()

def mostarNumeros():
    for numero in range(1,6):
        print("numero: " , numero)

mostarNumeros()

def mostarNombre(): 
    nombre = input("Introduce tu nombre: ")
