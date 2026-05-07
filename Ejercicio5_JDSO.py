# funciones en Python

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Funcion para mostrar una lista de tareas asignadas 
def mostrar_tareas(t1, t2, t3, t4):
    # Une cada tarea en formato de lista 
    resumen = "Tareas asignadas: \n- " + t1 +"\n- " + t2 + "\n- " + t3 + "\n- " + t4
    return resumen # Devuelve el resumen completo 

# Solicitamos al usuario cuatro tareas 
tarea1 = input("ingrese tarea 1: ")
tarea2 = input("ingrese tarea 2: ")
tarea3 = input("ingrese tarea 3: ")
tarea4 = input("ingrese tarea 4: ")

# Obtenemos el resumen usando la funcion 
resultado = mostrar_tareas(tarea1, tarea2, tarea3, tarea4)

# Mostramos las tareas 
print("🔷 Resumen de tareas: \n" + resultado)
