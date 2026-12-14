"""Juego del ahorcado de vocabulario informático (versión de consola, un solo archivo).

Ejecución: python ahorcado_completo.py
"""

import random

# ---------------------------------------------------------------------------
# DATOS DEL JUEGO
# ---------------------------------------------------------------------------

MAX_ERRORES = 6

# Diccionario: la clave es la categoría y el valor es la lista de palabras de esa categoría.
BANCO_PALABRAS = {
    "Programación": ["python", "programar", "algoritmo", "variable", "bucle"],
    "Hardware": ["computadora", "teclado", "pantalla", "procesador", "memoria"],
    "Internet y software": ["internet", "navegador", "servidor", "archivo"],
}

# Se usa una tupla porque los dibujos no cambian mientras se ejecuta el programa.
DIBUJOS = (
r"""
  +---+
  |   |
      |
      |
      |
=========
""",
r"""
  +---+
  |   |
  O   |
      |
      |
=========
""",
r"""
  +---+
  |   |
  O   |
  |   |
      |
=========
""",
r"""
  +---+
  |   |
  O   |
 /|   |
      |
=========
""",
r"""
  +---+
  |   |
  O   |
 /|\  |
      |
=========
""",
r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
=========
""",
r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
=========
""",
)


# ---------------------------------------------------------------------------
# LÓGICA DEL JUEGO (no imprime nada: solo decide qué ocurre)
# ---------------------------------------------------------------------------

def elegir_palabra(banco):
    """Elige una categoría y una palabra al azar. Devuelve la tupla (categoria, palabra)."""
    categoria = random.choice(list(banco.keys()))
    palabra = random.choice(banco[categoria])
    return categoria, palabra


def palabra_adivinada(palabra, letras_adivinadas):
    """Devuelve True si todas las letras de la palabra ya fueron adivinadas."""
    return all(letra in letras_adivinadas for letra in palabra)


def mostrar_palabra(palabra, letras_adivinadas):
    """Devuelve la palabra con guiones bajos en las letras que aún no se adivinan."""
    return " ".join(letra if letra in letras_adivinadas else "_" for letra in palabra)


def validar_letra(entrada, letras_usadas):
    """Valida lo que escribió el jugador.

    Devuelve una tupla (letra, mensaje_error). Si la entrada es válida,
    mensaje_error es None; si no lo es, letra es None.
    """
    letra = entrada.strip().lower()

    if len(letra) != 1 or not letra.isalpha():
        return None, "Entrada no válida. Escribe una sola letra."

    if letra in letras_usadas:
        return None, "Ya ingresaste esa letra. Prueba con otra."

    return letra, None


def partida_terminada(palabra, letras_adivinadas, errores):
    """La partida termina si se adivinó la palabra o se alcanzó el máximo de errores."""
    return palabra_adivinada(palabra, letras_adivinadas) or errores >= MAX_ERRORES


# ---------------------------------------------------------------------------
# PANTALLA, ENTRADAS Y CICLO DE PARTIDAS
# ---------------------------------------------------------------------------

def mostrar_estado(categoria, palabra, letras_adivinadas, letras_usadas, errores):
    """Muestra el dibujo, la categoría, las letras usadas y la palabra con sus espacios."""
    print(DIBUJOS[errores])
    print("Categoría:", categoria)
    print("Letras usadas:", ", ".join(letras_usadas))
    print("Palabra:", mostrar_palabra(palabra, letras_adivinadas), "\n")


def pedir_letra(letras_usadas):
    """Pide una letra hasta que sea válida y no se haya usado antes."""
    while True:
        entrada = input("Escribe una letra: ")
        letra, mensaje_error = validar_letra(entrada, letras_usadas)
        if mensaje_error is None:
            return letra
        print(mensaje_error + "\n")


def jugar_partida():
    """Juega una partida completa. Devuelve True si el jugador ganó y False si perdió."""
    categoria, palabra = elegir_palabra(BANCO_PALABRAS)
    letras_adivinadas = []
    letras_usadas = []
    errores = 0

    print("\n¡Bienvenido al juego del ahorcado!")

    # La partida continúa mientras queden intentos y letras por adivinar.
    while not partida_terminada(palabra, letras_adivinadas, errores):
        mostrar_estado(categoria, palabra, letras_adivinadas, letras_usadas, errores)
        letra = pedir_letra(letras_usadas)
        letras_usadas.append(letra)

        if letra in palabra:
            letras_adivinadas.append(letra)
            print("¡Correcto!\n")
        else:
            errores += 1
            print("Esa letra no está en la palabra.\n")

    # Resultado final de la partida.
    print(DIBUJOS[errores])
    gano = palabra_adivinada(palabra, letras_adivinadas)
    if gano:
        print("¡Ganaste! La palabra era:", palabra)
    else:
        print("Se acabaron los intentos. La palabra era:", palabra)
    return gano


def preguntar_otra_vez():
    """Pregunta si se desea jugar otra vez. Devuelve True si la respuesta es 's'."""
    respuesta = input("\n¿Quieres jugar otra vez? (s/n): ").strip().lower()
    while respuesta != "s" and respuesta != "n":
        respuesta = input("Escribe s para sí o n para no: ").strip().lower()
    return respuesta == "s"


def main():
    """Controla el ciclo de partidas y lleva el marcador."""
    marcador = {"ganadas": 0, "perdidas": 0}
    jugar = True

    while jugar:
        if jugar_partida():
            marcador["ganadas"] += 1
        else:
            marcador["perdidas"] += 1
        print("Marcador -> Ganadas:", marcador["ganadas"], "| Perdidas:", marcador["perdidas"])
        jugar = preguntar_otra_vez()

    print("¡Gracias por jugar!")


if __name__ == "__main__":
    main()