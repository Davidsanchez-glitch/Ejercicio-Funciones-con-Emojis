# Funciones en python

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Funcion que calcula el pago total multiplicando horas x tarifa 
def calcular_pago(horas, tarifa):
    total = horas * tarifa # Realiza el calculo 
    return total # Devuelve el pago calculado

# Solicitamos cantidad de horas trabajadas
horas = float(input("Ingrese cantidad de horas trabajadas: "))

# Solicitamos tarifa por hora 
tarifa = float(input("Ingrese la tarifa por hora: "))

# Llamamos a la funcion para obtener el pago total
pago = calcular_pago(horas, tarifa)

# Mostramos el pago total al usuario 
print("🔷 el pago total es Q",pago)


