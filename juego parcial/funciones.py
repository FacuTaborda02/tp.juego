import random
from preguntas import preguntas as PREGUNTAS 

# -----------------------
# Funciones auxiliares
# -----------------------

def tirar_dado():
    """Devuelve un entero entre 1 y 6 e imprime el valor."""
    numero_dado = random.randint(1, 6)
    print(f"El número del dado es: {numero_dado}")
    return numero_dado


def trivia(preguntas_list):
    if len(preguntas_list) == 0:
        print("No quedan preguntas...")
        return 0


    pregunta = random.choice(preguntas_list)
    print("\n" + pregunta["pregunta"])
    print(f"a) {pregunta['respuesta_a']}")
    print(f"b) {pregunta['respuesta_b']}")
    print(f"c) {pregunta['respuesta_c']}")

    respuesta = input("Ingrese su respuesta (a/b/c): ").lower()
    while respuesta not in ("a", "b", "c"):
        respuesta = input("Ingrese su respuesta (a/b/c): ").lower()

    # Resultado
    if respuesta == pregunta["respuesta_correcta"]:
        print("¡Respuesta correcta! Ganaste 3000 puntos.")
        delta = 3000
    else:
        print("Respuesta incorrecta. Perdiste 3000 puntos.")
        delta = -3000

    # Quitar la pregunta usada de la lista local
    preguntas_list.remove(pregunta)
    return delta


def guardar_puntaje(nombre, puntos):
    """Agrega el puntaje al archivo puntajes"""
    with open("puntajes.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"{nombre}: {puntos}\n")


def mostrar_puntajes():
    try:
        with open("puntajes.txt", "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
            if contenido.strip() == "":
                print("Todavía no hay puntajes guardados.")
            else:
                print("\n=== PUNTAJES GUARDADOS ===")
                print(contenido)
    except FileNotFoundError:
        print("Aún no existe el archivo de puntajes.")


# -----------------------
# Lógica del juego
# -----------------------

def jugar_partida():
    """Ejecuta una partida completa."""
    tablero = [0, 1, -1, -1, 0, 1, -1, -1, 0, 1, -1, 0, 1, 0, 1]
    puntos = 15000
    posicion = 0

    nombre = input("Ingrese su nombre: ")

    # Crea una copia de las preguntas para que cada partida tenga su propio conjunto
    preguntas_local = PREGUNTAS.copy()

    print(f"Hola {nombre}, empezás con 15.000 puntos. ¡Suerte!")

    jugando = True
    while jugando:
        input("Presione 'Enter' para tirar el dado")
        dado = tirar_dado()
        posicion += dado

        # Ajuste si se pasa del final
        if posicion >= len(tablero) - 1:
            posicion = len(tablero) - 1

        casilla = tablero[posicion]
        if casilla == 1:
            puntos += 3000
            print("¡Ganaste 3000 puntos!")
        elif casilla == -1:
            puntos -= 3000
            print("¡Perdiste 3000 puntos!")
        else:
            print("¡Trivia!")
            puntos += trivia(preguntas_local)

        print(f"Estás en la casilla {posicion + 1}")
        print(f"Puntos actuales: {puntos}")

        # Fin del juego
        if puntos <= 0:
            print("Perdiste todos los puntos. Fin del juego.")
            jugando = False
        elif posicion == len(tablero) - 1:
            print("¡Llegaste al final del tablero! ¡Ganaste!")
            jugando = False

    # Guardar puntaje final
    guardar_puntaje(nombre, puntos)
    print("Tu puntaje final ha sido guardado.\n")


