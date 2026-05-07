# funciones en Python

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Función que genera un correo institucional con formato nombre.apellido@dominio
def generar_correo(nombre, apellido, dominio):
    # Convierte todo a minúsculas y construye el correo
    correo = nombre.lower() + "." + apellido.lower() + "@" + dominio.lower()
    return correo  # Devuelve el correo final

# Solicitamos datos al usuario
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
dominio = input("Ingrese el dominio de la empresa (ej. empresa.com): ")

# Generamos el correo usando la función
correo_final = generar_correo(nombre, apellido, dominio)

# Mostramos el correo resultante
print("🔹 Su correo institucional es:", correo_final)