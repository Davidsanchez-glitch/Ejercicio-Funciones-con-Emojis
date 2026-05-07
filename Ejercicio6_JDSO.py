# Funciones en python

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Lista vacía que representa el menú del restaurante
menu = []

# Mostrar mensaje de bienvenida
print("🍽 Bienvenido al Sistema de Menú de Restaurante\n")

# Iniciamos un bucle infinito que solo se romperá cuando el usuario elija salir
while True:

    # Mostramos las opciones del menú principal
    print("\nSeleccione una opción:")
    print("1. Agregar un plato")
    print("2. Eliminar un plato")
    print("3. Mostrar el menú actual")
    print("4. Salir")

    # Solicitamos al usuario que ingrese su opción
    opcion = input("Ingrese el número de la opción deseada: ")

    # Opción 1: Agregar un plato
    if opcion == "1":
        nuevo_plato = input("Ingrese el nombre del plato a agregar: ").strip()
        menu.append(nuevo_plato)
        print(f"✅ Plato '{nuevo_plato}' agregado correctamente al menú.")

    # Opción 2: Eliminar un plato
    elif opcion == "2":

        eliminar_plato = input("Ingrese el nombre del plato a eliminar: ").strip()

        if eliminar_plato in menu:
            menu.remove(eliminar_plato)
            print(f"🗑 Plato '{eliminar_plato}' eliminado del menú.")
        else:
            print(f"⚠️ El plato '{eliminar_plato}' no se encuentra en el menú.")

    # Opción 3: Mostrar el menú actual
    elif opcion == "3":

        if len(menu) == 0:
            print("📭 El menú está vacío. No hay platos registrados.")

        else:
            print("\n📋 Menú del Restaurante:")

            for idx, plato in enumerate(menu, start=1):
                print(f"{idx}. {plato}")

    # Opción 4: Salir del programa
    elif opcion == "4":
        print("👋 Gracias por usar el sistema. ¡Hasta pronto!")
        break  # Rompemos el bucle while para salir del programa

    # Si el usuario escribe una opción inválida
    else:
        print("❌ Opción inválida. Por favor ingrese un número del 1 al 4.")        