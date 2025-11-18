from funciones import jugar_partida,mostrar_puntajes
import random

menu = True 
while menu:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Jugar")
        print("2. Ver puntajes")
        print("3. Salir")

        opcion = input("Elija una opción: ").strip()

        if opcion == "1":
            jugar_partida()
        elif opcion == "2":
            mostrar_puntajes()
        elif opcion == "3":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

