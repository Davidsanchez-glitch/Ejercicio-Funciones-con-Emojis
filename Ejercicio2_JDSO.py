# Funciones en Python 

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Funcion para concatenar tres proyectos en una sola cadena
def concatenar_proyectos(p1, p2, p3):
    resultado = p1 + " | " + p2 + " | " + p3 # Separa con |
    return resultado # Devuelve la cadena combinada 

#Solicitamos los nombres de tres proyectos 
proyecto1 = input("📚 nombre del proyecto 1: ")
proyecto2 = input("📚 nombre del proyecto 2: ")
proyecto3 = input("📚 nombre del proyecto 3: ")

# Llamamos a la funcion para combinar los nombres 
lista = concatenar_proyectos(proyecto1,proyecto2,proyecto3)

# Mostramos la lista de proyectos en una sola linea
print("🔷 Proyectos activos: ", lista)