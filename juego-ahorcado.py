import random

# Palabras que el juego puede escoger
palabras = ["python", "computadora", "programar", "teclado", "pantalla"]

# Dibujo del ahorcado para cada cantidad de errores
dibujos = [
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
"""
]

respuesta = "s"

# Este ciclo permite jugar varias partidas
while respuesta == "s":
    palabra_secreta = random.choice(palabras)
    letras_adivinadas = []
    letras_usadas = []
    errores = 0
    max_errores = 6

    print("\n¡Bienvenido al juego del ahorcado!")

    # La partida continúa mientras queden intentos y letras por adivinar
    while errores < max_errores and not all(
        letra in letras_adivinadas for letra in palabra_secreta
    ):
        print(dibujos[errores])
        print("Letras usadas:", letras_usadas)

        print("Palabra: ", end="")
        for letra in palabra_secreta:
            if letra in letras_adivinadas:
                print(letra, end=" ")
            else:
                print("_", end=" ")
        print("\n")

        letra = input("Escribe una letra: ").lower()

        # Verifica que se haya escrito una sola letra
        if len(letra) != 1 or not letra.isalpha():
            print("Entrada no válida. Escribe una sola letra.\n")
            continue

        # Evita que se vuelva a ingresar una letra usada
        if letra in letras_usadas:
            print("Ya ingresaste esa letra. Prueba con otra.\n")
            continue

        letras_usadas.append(letra)

        if letra in palabra_secreta:
            letras_adivinadas.append(letra)
            print("¡Correcto!\n")
        else:
            errores += 1
            print("Esa letra no está en la palabra.\n")

    # Muestra el resultado final de la partida
    print(dibujos[errores])

    if all(letra in letras_adivinadas for letra in palabra_secreta):
        print("¡Ganaste! La palabra era:", palabra_secreta)
    else:
        print("Se acabaron los intentos. La palabra era:", palabra_secreta)

    # Pregunta si se desea jugar otra vez
    respuesta = input("\n¿Quieres jugar otra vez? (s/n): ").lower()

    while respuesta != "s" and respuesta != "n":
        respuesta = input("Escribe s para sí o n para no: ").lower()

print("¡Gracias por jugar!")
