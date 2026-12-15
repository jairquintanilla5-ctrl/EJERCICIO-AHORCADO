# EJERCICIO-AHORCADO
TAREA DEL JUEGO DEL AHORCADO
https://youtu.be/jox9s__GX8o
EXPLICACION DEL FUNCIONAMIENTO DEL CODIGO COMPLETO DEL JUEGO DEL AHORCADO
https://youtu.be/0r0CvD64vr0
# Nombre del proyecto

**Juego del Ahorcado de vocabulario informático**

Proyecto integrador: *El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas*

## Nombre

- Pablo Quintanilla 

Universidad Internacional del Ecuador (UIDE) | Materia: Lógica de programación

## Objetivo del sistema

Ofrecer un juego de consola, hecho en Python, para practicar vocabulario informático de forma activa y entretenida. El jugador descubre una palabra secreta de una categoría (Programación, Hardware, Internet y software) escribiendo letras, con un máximo de 6 errores por partida.

## Descripción de funcionalidades

- **Elección de la palabra:** el programa elige una palabra al azar de un banco organizado por categorías y muestra la categoría como pista.
- **Estado de la partida:** muestra la palabra con guiones bajos, revela las letras acertadas y dibuja el ahorcado según los errores (de 0 a 6).
- **Validación de la entrada:** rechaza lo que no sea una sola letra y avisa cuando la letra ya se usó.
- **Resultado:** detecta la victoria (palabra completa) o la derrota (6 errores) y muestra la palabra.
- **Varias partidas:** permite jugar otra vez sin cerrar el programa y lleva el marcador de partidas ganadas y perdidas.

## Fecha

Diciembre de 2026

---

## Estructura del repositorio

| Archivo | Contenido |
|---|---|
| `juego-ahorcado.py` | Programa principal: pantalla, entradas del jugador y ciclo de partidas. |
| `logica.py` | Funciones de la lógica del juego (elegir palabra, validar letra, detectar fin de partida). |
| `palabras.py` | Banco de palabras, en un diccionario por categorías. |
| `dibujos.py` | Los 7 dibujos del ahorcado, en una tupla. |
| `test_logica.py` | Pruebas automáticas de la lógica. |
| `diagramas/` | Diagramas de flujo, de casos de uso y de arquitectura. |

## Requisitos y ejecución

- Python 3.8 o superior. No requiere instalar librerías ni conexión a internet.

```bash
python juego-ahorcado.py
```

## Pruebas

```bash
python -m unittest -v
```

## Relación con las unidades de la asignatura

- **Unidad 2:** variables, tipos de datos y operadores; algoritmos y diagramas de flujo.
- **Unidad 3:** condicionales (`if`), operadores relacionales y lógicos, y bucles (`while`).
- **Unidad 4:** listas, tuplas y diccionarios; funciones y parámetros.
